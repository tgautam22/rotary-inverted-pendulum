import numpy as np
import gymnasium as gym
from gymnasium import spaces
import mujoco


class RotaryPendulumEnv(gym.Env):

    def __init__(self, xml_path):
        self.model = mujoco.MjModel.from_xml_path(xml_path)
        self.data = mujoco.MjData(self.model)

        self.frame_skip = 10
        self.dt = self.model.opt.timestep * self.frame_skip
        self.max_steps = 500
        self.arm_limit = 2 * np.pi
        self.limit_penalty = 10.0

        self.torque_max = 0.35
        self.Kt = 0.1562
        self.Ke = 0.1562
        self.R = 3.2

        self.arm_res = 2 * np.pi / 16384
        self.pend_res = 2 * np.pi / 4096

        self.observation_space = spaces.Box(low=-np.inf, high=np.inf, shape=(6,), dtype=np.float32)
        self.action_space = spaces.Box(low=-1.0, high=1.0, shape=(1,), dtype=np.float32)

    def _measure(self):
        arm = np.round(self.data.qpos[0] / self.arm_res) * self.arm_res
        pend = np.round((self.data.qpos[1] + self.pend_offset) / self.pend_res) * self.pend_res
        return arm, pend

    def _get_obs(self):
        arm, pend = self._measure()
        arm_vel = (arm - self.last_arm) / self.dt
        pend_vel = (pend - self.last_pend) / self.dt
        self.last_arm, self.last_pend = arm, pend

        obs = np.array([
            arm,
            np.sin(pend),
            np.cos(pend),
            arm_vel,
            pend_vel,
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

        self.model.actuator_gear[0, 0] = self.np_random.uniform(0.8, 1.1)
        self.V_max = self.np_random.uniform(11.0, 14.0)
        self.model.dof_frictionloss[0] = self.np_random.uniform(0.0, 0.005)
        self.model.dof_frictionloss[1] = self.np_random.uniform(0.0, 0.001)
        self.model.dof_damping[0] = self.np_random.uniform(0.0, 0.0002)
        self.model.dof_damping[1] = self.np_random.uniform(0.0, 0.0001)
        self.delay = self.np_random.integers(0, 4)
        self.pend_offset = self.np_random.uniform(-0.035, 0.035)

        mujoco.mj_forward(self.model, self.data)

        self.current_step = 0
        self.prev_action = 0.0
        self.prev_torque = 0.0
        self.last_arm, self.last_pend = self._measure()

        return self._get_obs(), {}

    def step(self, action):
        action = float(np.clip(action[0], -1.0, 1.0))
        torque_cmd = action * self.torque_max

        for i in range(self.frame_skip):
            torque = self.prev_torque if i < self.delay else torque_cmd
            arm_vel = self.data.qvel[0]
            torque_hi = self.Kt * (self.V_max - self.Ke * arm_vel) / self.R
            torque_lo = self.Kt * (-self.V_max - self.Ke * arm_vel) / self.R
            self.data.ctrl[0] = np.clip(torque, torque_lo, torque_hi)
            mujoco.mj_step(self.model, self.data)

        self.prev_torque = torque_cmd

        reward = self._get_reward(action)
        self.prev_action = action
        obs = self._get_obs()

        self.current_step += 1
        terminated = bool(abs(self.data.qpos[0]) > self.arm_limit)
        truncated = self.current_step >= self.max_steps

        if terminated:
            reward -= self.limit_penalty

        return obs, float(reward), terminated, truncated, {}
