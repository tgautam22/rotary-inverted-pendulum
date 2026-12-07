from pathlib import Path

import imageio
import mujoco
from stable_baselines3 import PPO

from pendulum_env import RotaryPendulumEnv

TRIAL = "trial3"
N_EPISODES = 3
WIDTH, HEIGHT = 1280, 720
FPS = 50

SIM_DIR = Path(__file__).parent
RESULTS_DIR = SIM_DIR / "results"

env = RotaryPendulumEnv(str(SIM_DIR / "pendulum.xml"))
model = PPO.load(str(SIM_DIR / "models" / TRIAL / "best_model"))
renderer = mujoco.Renderer(env.model, height=HEIGHT, width=WIDTH)

camera = mujoco.MjvCamera()
camera.lookat[:] = [0.0, 0.0, 0.02]
camera.distance = 0.7
camera.azimuth = 135
camera.elevation = -15

steps_per_frame = round(1 / (FPS * env.dt))
frames = []

for episode in range(N_EPISODES):
    obs, _ = env.reset(seed=episode)
    for step in range(env.max_steps):
        action, _ = model.predict(obs, deterministic=True)
        obs, _, terminated, truncated, _ = env.step(action)

        if step % steps_per_frame == 0:
            renderer.update_scene(env.data, camera)
            frames.append(renderer.render())

        if terminated or truncated:
            break

RESULTS_DIR.mkdir(exist_ok=True)
imageio.mimsave(RESULTS_DIR / f"{TRIAL}_swingup.mp4", frames, fps=FPS)

gif_frames = [f[::2, ::2] for f in frames[: env.max_steps // steps_per_frame : 2]]
imageio.mimsave(RESULTS_DIR / f"{TRIAL}_swingup.gif", gif_frames, duration=1000 * 2 / FPS, loop=0)

print(f"Saved {len(frames)} frames to {RESULTS_DIR}")
