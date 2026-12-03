# Mass Properties

Source: SolidWorks Mass Properties, per part, each in its **own part coordinate system** (Configuration: Default).
Units: grams (g), millimeters (mm), g·mm². Inertia uses positive tensor notation.

## Assumptions

- Printed parts: PETG, 15% infill, 2 perimeters. Masses from PrusaSlicer, entered with Override Mass.
- Bearings: 10 g each (package mass of 20 bearings ÷ 20), entered with Override Mass.
- Linear rods: steel, mass from material density.
- Motor assembly: 129 g from the motor datasheet (likely motor only, not the bundled encoder).
- Encoder magnet: left out (under 1 g, on the rotation axis).

## Summary

| Part | Link | Qty | Mass (g) | Mass source |
|---|---|---|---|---|
| motor-base | Arm | 1 | 10.78 | Slicer |
| encoder-housing | Arm | 1 | 3.91 | Slicer |
| AS5600-encoder | Arm | 1 | 2.20 | Datasheet |
| bearing | Arm | 2 | 10.00 | Datasheet |
| linear-rod | Pendulum | 2 | 58.81 | CAD/Material |
| L-linkage | Pendulum | 1 | 7.48 | Slicer |
| collar | Pendulum | 1 | 1.51 | Slicer |
| magnet-cap | Pendulum | 1 | 0.95 | Slicer |
| motor-stand | Base | 1 | 106.67 | Slicer |
| motor-assembly | Base | 1 | 129.00 | Datasheet |

**Arm total:** 36.89 g · **Pendulum total:** 127.56 g · **Base total:** 235.67 g

---

# Per-Part Details

## Arm

### motor-base

| Property | Value |
|---|---|
| Mass | 10.78 g (overridden) |
| Volume | 19504.47 mm³ |
| Surface area | 8699.96 mm² |
| Center of mass (x, y, z) | -0.77, 10.12, 0.00 mm |

**Principal axes and moments (at COM)**

| Axis | Direction | Moment (g·mm²) |
|---|---|---|
| Ix | (0.92, -0.38, 0.00) | Px = 2397.98 |
| Iy | (0.00, 0.00, -1.00) | Py = 2426.01 |
| Iz | (0.38, 0.92, 0.00) | Pz = 2651.31 |

**Inertia at COM, aligned with output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 2434.67 | -89.16 | 0.00 |
| y | -89.16 | 2614.62 | 0.00 |
| z | 0.00 | 0.00 | 2426.01 |

**Inertia at output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 3539.60 | -172.99 | 0.00 |
| y | -172.99 | 2620.98 | 0.00 |
| z | 0.00 | 0.00 | 3537.30 |

### encoder-housing

| Property | Value |
|---|---|
| Mass | 3.91 g (overridden) |
| Volume | 5334.70 mm³ |
| Surface area | 3473.44 mm² |
| Center of mass (x, y, z) | 0.00, 4.60, 0.63 mm |

**Principal axes and moments (at COM)**

| Axis | Direction | Moment (g·mm²) |
|---|---|---|
| Ix | (1.00, 0.00, 0.00) | Px = 371.96 |
| Iy | (0.00, -0.09, -1.00) | Py = 483.07 |
| Iz | (0.00, 1.00, -0.09) | Pz = 737.49 |

**Inertia at COM, aligned with output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 371.96 | 0.00 | 0.00 |
| y | 0.00 | 735.47 | 22.56 |
| z | 0.00 | 22.56 | 485.09 |

**Inertia at output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 456.15 | 0.00 | 0.00 |
| y | 0.00 | 737.02 | 33.85 |
| z | 0.00 | 33.85 | 567.73 |

### AS5600-encoder (sits inside encoder-housing)

| Property | Value |
|---|---|
| Mass | 2.20 g (overridden) |
| Volume | 944.08 mm³ |
| Surface area | 1493.42 mm² |
| Center of mass (x, y, z) | -0.06, -1.12, -0.15 mm |

**Principal axes and moments (at COM)**

| Axis | Direction | Moment (g·mm²) |
|---|---|---|
| Ix | (0.00, 0.01, 1.00) | Px = 79.27 |
| Iy | (1.00, 0.00, 0.00) | Py = 93.32 |
| Iz | (0.00, 1.00, -0.01) | Pz = 163.66 |

**Inertia at COM, aligned with output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 93.32 | 0.26 | -0.06 |
| y | 0.26 | 163.66 | 0.80 |
| z | -0.06 | 0.80 | 79.28 |

**Inertia at output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 96.11 | 0.40 | -0.04 |
| y | 0.40 | 163.71 | 1.17 |
| z | -0.04 | 1.17 | 82.03 |

### bearing (×2)

| Property | Value |
|---|---|
| Mass | 10.00 g each (overridden) |
| Volume | 2309.07 mm³ |
| Surface area | 1319.47 mm² |
| Center of mass (x, y, z) | 0.00, 0.00, 3.50 mm |

**Principal axes and moments (at COM)**

| Axis | Direction | Moment (g·mm²) |
|---|---|---|
| Ix | (1.00, 0.00, 0.00) | Px = 383.33 |
| Iy | (0.00, 1.00, 0.00) | Py = 383.33 |
| Iz | (0.00, 0.00, 1.00) | Pz = 685.00 |

**Inertia at COM, aligned with output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 383.33 | 0.00 | 0.00 |
| y | 0.00 | 383.33 | 0.00 |
| z | 0.00 | 0.00 | 685.00 |

**Inertia at output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 505.83 | 0.00 | 0.00 |
| y | 0.00 | 505.83 | 0.00 |
| z | 0.00 | 0.00 | 685.00 |

## Pendulum

### linear-rod (×2)

| Property | Value |
|---|---|
| Mass | 58.81 g each |
| Volume | 7539.82 mm³ |
| Surface area | 3870.44 mm² |
| Center of mass (x, y, z) | 0.00, 0.00, 75.00 mm |

**Principal axes and moments (at COM)**

| Axis | Direction | Moment (g·mm²) |
|---|---|---|
| Ix | (0.00, 0.00, 1.00) | Px = 470.48 |
| Iy | (0.00, -1.00, 0.00) | Py = 110505.14 |
| Iz | (1.00, 0.00, 0.00) | Pz = 110505.14 |

**Inertia at COM, aligned with output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 110505.14 | 0.00 | 0.00 |
| y | 0.00 | 110505.14 | 0.00 |
| z | 0.00 | 0.00 | 470.48 |

**Inertia at output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 441314.85 | 0.00 | 0.00 |
| y | 0.00 | 441314.85 | 0.00 |
| z | 0.00 | 0.00 | 470.48 |

### L-linkage

| Property | Value |
|---|---|
| Mass | 7.48 g (overridden) |
| Volume | 8218.33 mm³ |
| Surface area | 5890.53 mm² |
| Center of mass (x, y, z) | 0.00, 26.59, 13.24 mm |

**Principal axes and moments (at COM)**

| Axis | Direction | Moment (g·mm²) |
|---|---|---|
| Ix | (0.00, 0.43, 0.90) | Px = 676.66 |
| Iy | (0.00, -0.90, 0.43) | Py = 2281.37 |
| Iz | (1.00, 0.00, 0.00) | Pz = 2708.65 |

**Inertia at COM, aligned with output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 2708.65 | 0.03 | 0.01 |
| y | 0.03 | 1983.71 | 623.74 |
| z | 0.01 | 623.74 | 974.31 |

**Inertia at output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 9308.98 | 0.03 | 0.02 |
| y | 0.03 | 3294.08 | 3256.57 |
| z | 0.02 | 3256.57 | 6264.27 |

### collar

| Property | Value |
|---|---|
| Mass | 1.51 g (overridden) |
| Volume | 1837.48 mm³ |
| Surface area | 1499.23 mm² |
| Center of mass (x, y, z) | 0.02, 5.00, 0.66 mm |

**Principal axes and moments (at COM)**

| Axis | Direction | Moment (g·mm²) |
|---|---|---|
| Ix | (1.00, 0.00, -0.05) | Px = 48.01 |
| Iy | (-0.05, 0.00, -1.00) | Py = 52.24 |
| Iz | (0.00, 1.00, 0.00) | Pz = 71.80 |

**Inertia at COM, aligned with output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 48.02 | 0.00 | -0.22 |
| y | 0.00 | 71.80 | 0.00 |
| z | -0.22 | 0.00 | 52.22 |

**Inertia at output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 86.43 | 0.18 | -0.20 |
| y | 0.18 | 72.46 | 4.98 |
| z | -0.20 | 4.98 | 89.97 |

### magnet-cap

| Property | Value |
|---|---|
| Mass | 0.95 g (overridden) |
| Volume | 1066.57 mm³ |
| Surface area | 788.54 mm² |
| Center of mass (x, y, z) | 0.00, 3.83, 0.00 mm |

**Principal axes and moments (at COM)**

| Axis | Direction | Moment (g·mm²) |
|---|---|---|
| Ix | (0.00, 0.00, 1.00) | Px = 17.71 |
| Iy | (1.00, 0.00, 0.00) | Py = 17.71 |
| Iz | (0.00, 1.00, 0.00) | Pz = 25.83 |

**Inertia at COM, aligned with output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 17.71 | 0.00 | 0.00 |
| y | 0.00 | 25.83 | 0.00 |
| z | 0.00 | 0.00 | 17.71 |

**Inertia at output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 31.67 | 0.00 | 0.00 |
| y | 0.00 | 25.83 | 0.00 |
| z | 0.00 | 0.00 | 31.67 |

## Base (fixed, not needed for sim)

### motor-stand

| Property | Value |
|---|---|
| Mass | 106.67 g (overridden) |
| Volume | 270079.76 mm³ |
| Surface area | 63203.03 mm² |
| Center of mass (x, y, z) | -6.67, -70.95, 6.95 mm |

**Principal axes and moments (at COM)**

| Axis | Direction | Moment (g·mm²) |
|---|---|---|
| Ix | (0.63, 0.46, -0.62) | Px = 194039.25 |
| Iy | (-0.32, 0.89, 0.34) | Py = 329196.06 |
| Iz | (0.71, -0.01, 0.71) | Pz = 413589.47 |

**Inertia at COM, aligned with output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 318098.40 | 40169.49 | -95278.65 |
| y | 40169.49 | 300237.39 | -38275.25 |
| z | -95278.65 | -38275.25 | 318489.00 |

**Inertia at output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 860173.14 | 90627.71 | -100219.98 |
| y | 90627.71 | 310128.43 | -90855.88 |
| z | -100219.98 | -90855.88 | 860156.44 |

### motor-assembly

| Property | Value |
|---|---|
| Mass | 129.00 g (overridden) |
| Volume | 31064.22 mm³ |
| Surface area | 37208.52 mm² |
| Center of mass (x, y, z) | -6.74, 15.56, 18.68 mm |

**Principal axes and moments (at COM)**

| Axis | Direction | Moment (g·mm²) |
|---|---|---|
| Ix | (0.77, 0.00, 0.64) | Px = 25057.14 |
| Iy | (0.64, 0.00, -0.77) | Py = 25202.04 |
| Iz | (0.00, 1.00, 0.00) | Pz = 32323.58 |

**Inertia at COM, aligned with output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 25116.51 | 17.85 | 71.25 |
| y | 17.85 | 32323.53 | -0.18 |
| z | 71.25 | -0.18 | 25142.72 |

**Inertia at output coordinate system (g·mm²)**

| | x | y | z |
|---|---|---|---|
| x | 101351.10 | -13509.00 | -16171.96 |
| y | -13509.00 | 83200.48 | 37487.66 |
| z | -16171.96 | 37487.66 | 62222.53 |

---
