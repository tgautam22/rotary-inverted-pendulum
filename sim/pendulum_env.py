import numpy as np
import gymnasium as gym
from gymnasium import spaces
import mujoco


class RotaryPendulumEnv(gym.Env):

    def __init__(self, xml_path):
        self.model = mujoco.MjModel.from_xml_path(xml_path)
        self.data = mujoco.MjData(self.model)

        self.frame_skip = 10
        self.max_steps = 500
        self.prev_action = 0.0
        self.arm_limit = 2 * np.pi
        self.limit_penalty = 10.0

        self.observation_space = spaces.Box(low=-np.inf, high=np.inf, shape=(6,), dtype=np.float32)
        self.action_space = spaces.Box(low=-1.0, high=1.0, shape=(1,), dtype=np.float32)

    def _get_obs(self):
        arm_angle = self.data.qpos[0]
        pendulum_angle = self.data.qpos[1]
        arm_vel = self.data.qvel[0]
        pendulum_vel = self.data.qvel[1]

        obs = np.array([
            arm_angle,
            np.sin(pendulum_angle),
            np.cos(pendulum_angle),
            arm_vel,
            pendulum_vel,
            self.prev_action,
        ], dtype=np.float32)

        return obs

    def _get_reward(self, action):
        arm_angle = self.data.qpos[0]
        pendulum_angle = self.data.qpos[1]

        error = np.arccos(-np.cos(pendulum_angle))
        upright = 1 - error / np.pi
        arm_penalty = 0.1 * (arm_angle / self.arm_limit) ** 2
        effort_penalty = 0.01 * action ** 2
        smooth_penalty = 0.05 * (action - self.prev_action) ** 2

        reward = upright - arm_penalty - effort_penalty - smooth_penalty

        return reward

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        mujoco.mj_resetData(self.model, self.data)

        self.data.qpos[0] = self.np_random.uniform(-0.1, 0.1)
        self.data.qpos[1] = self.np_random.uniform(-0.05, 0.05)

        self.model.actuator_gear[0, 0] = self.np_random.uniform(0.8, 1.2)
        self.model.dof_frictionloss[0] = self.np_random.uniform(0.0, 0.005)
        self.model.dof_frictionloss[1] = self.np_random.uniform(0.0, 0.001)
        self.model.dof_damping[0] = self.np_random.uniform(0.0, 0.0002)
        self.model.dof_damping[1] = self.np_random.uniform(0.0, 0.0001)
        self.delay_steps = self.np_random.integers(0, 2)

        mujoco.mj_forward(self.model, self.data)

        self.current_step = 0
        self.prev_action = 0.0
        self.action_queue = [0.0] * self.delay_steps

        return self._get_obs(), {}

    def step(self, action):
        action = float(np.clip(action[0], -1.0, 1.0))

        self.action_queue.append(action)
        applied_action = self.action_queue.pop(0)
        self.data.ctrl[0] = applied_action * 0.35

        for _ in range(self.frame_skip):
            mujoco.mj_step(self.model, self.data)

        reward = self._get_reward(action)
        self.prev_action = action
        obs = self._get_obs()

        self.current_step += 1
        terminated = bool(abs(self.data.qpos[0]) > self.arm_limit)
        truncated = self.current_step >= self.max_steps

        if terminated:
            reward -= self.limit_penalty

        return obs, float(reward), terminated, truncated, {}
