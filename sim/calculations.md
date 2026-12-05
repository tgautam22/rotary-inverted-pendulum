# 4015 BLDC Motor

## Formulas

T = Kt × I

I = (V − Ke × ω) / R

V = I × R + Ke × ω

Kt = Ke

Ke = 60 / (2π × Kv)

R = R_phase × 2/3

V_max = V_supplied / 2

ω_fade = (V_max − I_max × R) / Ke

## Datasheet

Kv = 61 rpm/V

Ke_datasheet = 0.1562 V/(rad/s)

R_phase = 4.8 Ω (delta wound)

Pole pairs = 11

T_max = 0.35 N·m

I_max (motor) = 4 A

I_max (driver, DRV8313) = 2.5 A

V_supplied = 24 V

## Calculations

Ke_from_Kv = 60 / (2π × Kv) = 60 / (2π × 61) = 0.1566 V/(rad/s)

Kt = Ke_datasheet = 0.1562 N·m/A

R = R_phase × 2/3 = 4.8 × 2/3 = 3.2 Ω

I_max = T_max / Kt = 0.35 / 0.1562 = 2.24 A

V_max = V_supplied / 2 = 24 / 2 = 12 V

ω_fade = (V_max − I_max × R) / Ke = (12 − 2.24 × 3.2) / 0.1562 = 30.9 rad/s

## Sim Parameters

Action = torque

T_max = ±0.35 N·m

ω_fade = 30.9 rad/s

## Hardware Parameters (SimpleFOC)

Torque control = estimated current

Pole pairs = 11

R = 3.2 Ω

Kv = 61 rpm/V

I_limit = 2.24 A

V_supplied = 24 V

I_target = T_target / Kt

V = I_target × R + Ke × ω

**Example: T_target = 0.2 N·m**

I_target = T_target / Kt = 0.2 / 0.1562 = 1.28 A

ω = 0 rad/s: V = I_target × R + Ke × ω = 1.28 × 3.2 + 0.1562 × 0 = 4.10 V

ω = 10 rad/s: V = I_target × R + Ke × ω = 1.28 × 3.2 + 0.1562 × 10 = 5.66 V

ω = −10 rad/s: V = I_target × R + Ke × ω = 1.28 × 3.2 + 0.1562 × (−10) = 2.53 V
