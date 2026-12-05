# Progress

## Trial 1

### Reward

**Bonus**
- **Upright:** 1 − error / π. Scores 0 hanging to 1 upright, losing the same amount for every degree off vertical. One term covers both jobs: higher swings earn more during swing-up, and being exactly vertical earns the most while balancing. Chose linear over cos because cos flattens near the top, so 10° off would score almost the same as perfect.

**Penalties**
- **Arm position:** −0.1 × (θ₁ / 2π)². Pulls the arm back toward center so it doesn't drift toward the wire limit. Squared so small drifts barely matter, stronger near the limit, max 0.1 so it never outweighs balancing.
- **Effort:** −0.01 × action². Small cost for using torque so it doesn't run full power when it doesn't need to. Kept small so it still uses full torque for the swing-up.
- **Smoothness:** −0.05 × (action − prev_action)². Penalizes big torque jumps between steps, since rapid flipping makes the real motor buzz, heat up, and shake with latency.
- **Arm past ±360°:** −10, episode ends. Protects the encoder wire. −10 is about 10 steps of perfect balancing, enough to make the limit clearly off-limits.
- **No speed penalty:** the pendulum needs speed to swing up, so it would fight the main goal. Add one only if it gets up but won't settle.

### Randomization (per episode)
- **Torque:** ×0.8 to 1.2. Estimated current mode error.
- **Joint1:** friction 0 to 0.005 N·m, damping 0 to 0.0002 N·m·s/rad. Unknown until swing test.
- **Joint2:** friction 0 to 0.001 N·m, damping 0 to 0.0001 N·m·s/rad. Unknown until swing test.
- **Delay:** 0 or 10 ms. USB and processing latency.
- **Start:** arm ±6°, pendulum ±3°. Homing and encoder zero error.
- **No mass randomization:** steel rods   dominate and are reliable.

### Training
- PPO, 4 envs, 1,000,000 steps (~5.5 min)
- 100 Hz control, 5 s episodes

### Results
- **Eval reward:** 481 / 500 (±6.8). Swings up fast, stays near vertical.
- **Episode length:** 500 / 500. Never hit the arm limit.
- **Viewer:** From hanging, the brain swings the pendulum up almost instantly and holds it balanced upright for the rest of the episode, never going past the arm limits.
