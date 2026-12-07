import csv
from pathlib import Path

import numpy as np
from stable_baselines3 import PPO

from pendulum_env import RotaryPendulumEnv

SIM_DIR = Path(__file__).parent
XML_PATH = str(SIM_DIR / "pendulum.xml")
RESULTS_DIR = SIM_DIR / "results"

TRIALS = ["trial1", "trial2", "trial3"]
N_RANDOM = 100
N_WORST = 50
BALANCE_DEG = 10
BALANCE_STEPS = 200
FADE_SPEED = 30.9


def set_worst_case(env, seed):
    env.model.actuator_gear[0, 0] = 0.8
    env.V_max = 11.0
    env.model.dof_frictionloss[0] = 0.005
    env.model.dof_frictionloss[1] = 0.001
    env.model.dof_damping[0] = 0.0002
    env.model.dof_damping[1] = 0.0001
    env.delay = 3
    env.pend_offset = 0.035 if seed % 2 == 0 else -0.035
    env.last_arm, env.last_pend = env._measure()
    return env._get_obs()


def run_episode(env, model, seed, worst):
    obs, _ = env.reset(seed=seed)
    if worst:
        obs = set_worst_case(env, seed)

    total_reward = 0.0
    hit_limit = False
    errors, arm_angles, arm_speeds = [], [], []

    for _ in range(env.max_steps):
        action, _ = model.predict(obs, deterministic=True)
        obs, reward, terminated, truncated, _ = env.step(action)
        total_reward += reward

        errors.append(np.degrees(np.arccos(-np.cos(env.data.qpos[1]))))
        arm_angles.append(abs(env.data.qpos[0]))
        arm_speeds.append(abs(env.data.qvel[0]))

        if terminated:
            hit_limit = True
        if terminated or truncated:
            break

    errors = np.array(errors)
    arm_speeds = np.array(arm_speeds)
    balanced = (not hit_limit) and len(errors) == env.max_steps and np.all(errors[-BALANCE_STEPS:] < BALANCE_DEG)

    swingup_time = np.nan
    precision = np.nan
    if balanced:
        outside = np.where(errors >= BALANCE_DEG)[0]
        swingup_time = (outside[-1] + 1) * env.dt if len(outside) else 0.0
        precision = errors[-BALANCE_STEPS:].mean()

    return {
        "balanced": balanced,
        "hit_limit": hit_limit,
        "reward": total_reward,
        "swingup_time": swingup_time,
        "precision": precision,
        "max_arm_speed": arm_speeds.max(),
        "time_above_fade": np.mean(arm_speeds > FADE_SPEED),
        "max_arm_travel": np.degrees(max(arm_angles)),
    }


def evaluate(trial, worst):
    env = RotaryPendulumEnv(XML_PATH)
    model = PPO.load(str(SIM_DIR / "models" / trial / "best_model"))
    n = N_WORST if worst else N_RANDOM
    eps = [run_episode(env, model, seed, worst) for seed in range(n)]

    return {
        "trial": trial,
        "test": "worst case" if worst else "randomized",
        "episodes": n,
        "success_%": 100 * np.mean([e["balanced"] for e in eps]),
        "arm_limit_hits": sum(e["hit_limit"] for e in eps),
        "avg_reward": np.mean([e["reward"] for e in eps]),
        "swingup_time_s": np.nanmean([e["swingup_time"] for e in eps]),
        "precision_deg": np.nanmean([e["precision"] for e in eps]),
        "max_arm_speed": max(e["max_arm_speed"] for e in eps),
        "time_above_fade_%": 100 * np.mean([e["time_above_fade"] for e in eps]),
        "max_arm_travel_deg": max(e["max_arm_travel"] for e in eps),
    }


results = [evaluate(trial, worst) for worst in [False, True] for trial in TRIALS]

RESULTS_DIR.mkdir(exist_ok=True)
with open(RESULTS_DIR / "evaluation.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

def fmt(value, spec, unit=""):
    return "-" if np.isnan(value) else f"{value:{spec}}{unit}"


lines = [
    "| Trial | Test | Success | Arm limit hits | Avg reward | Swing-up time | Precision | Max arm speed | Time above fade | Max arm travel |",
    "|---|---|---|---|---|---|---|---|---|---|",
]
for r in results:
    lines.append(
        f"| {r['trial']} | {r['test']} | {r['success_%']:.0f}% | {r['arm_limit_hits']}/{r['episodes']} "
        f"| {r['avg_reward']:.0f} | {fmt(r['swingup_time_s'], '.2f', ' s')} | {fmt(r['precision_deg'], '.2f', '°')} "
        f"| {r['max_arm_speed']:.1f} rad/s | {r['time_above_fade_%']:.2f}% | {r['max_arm_travel_deg']:.0f}° |"
    )

table = "\n".join(lines)
print(table)
with open(RESULTS_DIR / "evaluation.md", "w", encoding="utf-8") as f:
    f.write("# Evaluation\n\n" + table + "\n")
