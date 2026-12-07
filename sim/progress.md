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
- **No mass randomization:** steel rods dominate and are reliable.

### Training
- PPO, 4 envs, 1,000,000 steps (~5.5 min)
- 100 Hz control, 5 s episodes

### Results
- **Eval reward:** 481 / 500 (±6.8). Swings up fast, stays near vertical.
- **Episode length:** 500 / 500. Never hit the arm limit.
- **Viewer:** From hanging, the brain swings the pendulum up almost instantly and holds it balanced upright for the rest of the episode, never going past the arm limits.

## Trial 2

### Changes from Trial 1
- Added torque fade where the max torque drops with arm speed (τ_max = Kt × (V_max − Ke × ω) / R). The real motor loses torque at high speed since it runs out of voltage, so this makes it more accurate to the hardware
- Randomized the voltage ceiling (11 to 14 V) since the exact value depends on SimpleFOC settings
- Lowered the max torque randomization from ×1.2 to ×1.1 since ×1.2 was more torque than the motor and driver can actually give
- Changed delay from 0 or 10 ms to 0 to 3 ms since the brain will run on the ESP32, which is way faster
- Made the brain see what the encoders would actually read instead of MuJoCo's perfect values: angles rounded to encoder resolution (MT6701 0.022°, AS5600 0.088°), speeds calculated from angle changes like the ESP32 will, and a ±2° pendulum encoder offset for calibration error
- Reward and training settings stayed the same

### Results
- Got to 375 reward (±146) by 960k steps, but some episodes hit the arm limit
- Collapsed at 970k steps: one update changed the brain way too much (approx_kl 7.2 vs ~0.02 normally) and it started spinning the arm past the limit in under a second. Final reward 22.9
- Happened because the brain got very confident (std 0.088), so a small change in its actions counted as a huge change, and one bad batch pushed it over. Common PPO issue (policy collapse)
- best_model was saved before the collapse and works similar to Trial 1: quick flip to swing up, then balances the full 5 s
- Side note: Trial 1's brain also swung up and balanced in the new Trial 2 sim (watched by accident)
- Next: add target_kl to stop updates from changing the brain too much

## Trial 3

### Changes from Trial 2
- Added target_kl = 0.03 to PPO so one update can't change the brain too much. Fixes the Trial 2 collapse
- Everything else stayed the same so we know target_kl is what made the difference

### Results
- 481 reward (±0.95), all episodes lasted the full 500 steps. Same score as Trial 1 but in the harder, more realistic sim, and way more consistent than Trial 2 (±146)
- No collapse. target_kl cut off almost every update near the end (only 357 updates vs 1220 in Trial 1), so training got more careful. Fine here since it had already learned, but worth checking if a harder task gets stuck
- Brain stayed less overconfident (std 0.177 vs 0.088 in Trial 2), part of why it didn't collapse
- Viewer: still a quick flip to swing up, but then it settles and holds still upright instead of constantly moving while balancing
