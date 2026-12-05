# Simulation Parameters

Values for the MuJoCo model. Source: SolidWorks combined Mass Properties (see `mass-properties.md` for per-part data).

## Conventions

- Units: kg, m, kg·m²
- World origin: Joint0 (bottom of the motor encoder)
- All frames: Z up, X along the grey rod toward the pendulum end, Y by right-hand rule
- Home pose: grey rod along X, pendulum hanging straight down
- Inertia is taken at the link's COM, aligned with its frame, in tensor form (off-diagonals are sign-flipped from SolidWorks' positive tensor notation)

## Joints

| Joint | Parent → Child | Position in parent frame (m) | Axis |
|---|---|---|---|
| Joint0 | — | World origin (0, 0, 0) | Fixed |
| Joint1 | Link0 (Base) → Link1 (Arm) | (0, 0, 0.0311) | Z (0 0 1) |
| Joint2 | Link1 (Arm) → Link2 (Pendulum) | (0.13518, 0, 0.0220) | X (1 0 0) |

## Meshes

| Mesh | Link | Exported relative to |
|---|---|---|
| link0.STL | Base | Global_Coordinate_System (Joint0) |
| link1.STL | Arm | Joint1_Coordinate_System |
| link2.STL | Pendulum | Joint2_Coordinate_System |

## Links

### Link0: Base

Parts: motor-stand, motor-assembly

### Link1: Arm

Parts: motor-base, encoder-housing, AS5600-encoder, bearing ×2

| Property | Value |
|---|---|
| Mass | 0.03689 kg |
| COM (from Joint1) | (-0.00301, 0, 0.01847) m |
| Ixx, Iyy, Izz | 5.7666e-6, 1.0763e-5, 9.9876e-6 |
| Ixy, Ixz, Iyz | -2.98e-9, 3.6654e-7, 4.0e-10 |

### Link2: Pendulum

Parts: linear-rod ×2, L-linkage, collar, magnet-cap

| Property | Value |
|---|---|
| Mass | 0.12756 kg |
| COM (from Joint2) | (-0.04106, 0, -0.03858) m |
| Ixx, Iyy, Izz | 3.19995e-4, 5.91930e-4, 2.73225e-4 |
| Ixy, Ixz, Iyz | -4.382e-8, 1.67685e-4, 2.168e-8 |
