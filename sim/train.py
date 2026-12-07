from pathlib import Path

from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_vec_env
from stable_baselines3.common.callbacks import EvalCallback

from pendulum_env import RotaryPendulumEnv

TRIAL = "trial3"

SIM_DIR = Path(__file__).parent
XML_PATH = str(SIM_DIR / "pendulum.xml")
MODEL_DIR = SIM_DIR / "models" / TRIAL
LOG_DIR = SIM_DIR / "logs" / TRIAL

N_ENVS = 4
TOTAL_TIMESTEPS = 1_000_000

env = make_vec_env(lambda: RotaryPendulumEnv(XML_PATH), n_envs=N_ENVS, seed=0)
eval_env = make_vec_env(lambda: RotaryPendulumEnv(XML_PATH), n_envs=1, seed=100)

eval_callback = EvalCallback(
    eval_env,
    best_model_save_path=str(MODEL_DIR),
    log_path=str(LOG_DIR),
    eval_freq=10_000 // N_ENVS,
    n_eval_episodes=5,
    deterministic=True,
)

model = PPO("MlpPolicy", env, verbose=1, seed=0, target_kl=0.03)
model.learn(total_timesteps=TOTAL_TIMESTEPS, callback=eval_callback)
model.save(str(MODEL_DIR / "ppo_pendulum_final"))
