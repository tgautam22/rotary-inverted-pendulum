import time
from pathlib import Path

import mujoco.viewer
from stable_baselines3 import PPO

from pendulum_env import RotaryPendulumEnv

TRIAL = "trial3"

SIM_DIR = Path(__file__).parent
env = RotaryPendulumEnv(str(SIM_DIR / "pendulum.xml"))
model = PPO.load(str(SIM_DIR / "models" / TRIAL / "best_model"))

step_time = env.model.opt.timestep * env.frame_skip

obs, _ = env.reset()
with mujoco.viewer.launch_passive(env.model, env.data) as viewer:
    while viewer.is_running():
        start = time.time()

        action, _ = model.predict(obs, deterministic=True)
        obs, reward, terminated, truncated, _ = env.step(action)
        viewer.sync()

        if terminated or truncated:
            obs, _ = env.reset()

        time.sleep(max(0, step_time - (time.time() - start)))
