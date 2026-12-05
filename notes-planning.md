# Project Plan

1. Determine and order parts (actuator, bearings, rod, etc.)
2. Design parts
3. Assemble
4. Simulate
5. RL

# Parts

**Motor + Encoder**
- 4015 BDLC Gimbal Motor w/ MT6701 Magnetic Encoder
- https://www.amazon.ca/dp/B0G2LPC1C7?ref=ppx_yo2ov_dt_b_fed_asin_title&th=1
- 0.35Nm max torque
- 61KV speed
- 12/24/36V Wide Voltage

**Motor Driver**
- SimpleFOC Mini BLDC Motor Controller
- https://www.amazon.ca/dp/B0DRV88Z16?ref=ppx_yo2ov_dt_b_fed_asin_title

**Pendulum Encoder**
- AS5600 Magnetic Encoder
- https://www.amazon.ca/dp/B0DD7B64FB?ref=ppx_yo2ov_dt_b_fed_asin_title

**Bearings (2)**
- 608-ZZ 8z22z7mm
- https://www.amazon.ca/dp/B0F4XCJX1T?ref=ppx_yo2ov_dt_b_fed_asin_title

**Rods (2)**
- 8x150mm Linear Motion Rod Shaft
- amazon.ca/dp/B0BRKD83Q4?ref=ppx_yo2ov_dt_b_fed_asin_title
- +/- 0.5mm

**Microcontroller**
- ESP32-WROOM-32 (CP2102)
- https://www.amazon.ca/dp/B0CHBMFJBQref=ppx_yo2ov_dt_b_fed_asin_title&th=1

**Power Supply**
- SHNITPWR Universal Power Supply Adjustable DC 4V-24V 144W 6A AC/DC Adapter
- https://www.amazon.ca/dp/B0GSR47SHJ?ref=ppx_yo2ov_dt_b_fed_asin_title

**3D Print**
- Motor Base
- Motor Stand
- Shaft collar
- Magnet cap (acts as collar in other direction)
- Encoder housing (attached to base/plate)
- Rod link (L-linkage)

# Pipeline

**Model**
- Mujoco sim
- CAD
- STL
- XML, MJCF
- Frames
- Motor Parameters

**Train**
- Gymnasium
- Policy, Neural Network, PPO
- Domain randomization
- Episodes
- Rewards
- States
- Observation
- Termination
- Step
- Reset
- Model weights

**Deploy**
- ONNX
- Sensors
- Hardware considerations
- Action scaling
- Control loop

**Evaluation**

# Simulation

- Convert CAD models (SolidWorks) to STL files for Mujoco
- Mujoco > Isaac Sim (NVIDIA) because it is simpler, lighter, beginner friendly
- Mujoco file structure:
<mujoco model="two_link_robot">

  <option gravity="0 0 -9.81"/>

  <asset>
  </asset>

  <worldbody>
  </worldbody>

  <actuator>
  </actuator>

</mujoco>

- STL for visualization (assets)
<asset>
  <mesh name="link0_mesh" file="link0.STL"/>
  <mesh name="link1_mesh" file="link1.STL"/>
  <mesh name="link2_mesh" file="link2.STL"/>
</asset>

- Defining Links (notice parent/child relation of links)
<worldbody>

  <body name="link0">
    <geom type="mesh" mesh="link0_mesh"/>

    <body name="link1">
    <joint name="joint1" type="hinge" axis="0 1 0"/>
    <geom type="mesh" mesh="link1_mesh"/>

        <body name="link2">
            <joint name="joint2" type="hinge" axis="0 0 1"/>
            <geom type="mesh" mesh="link2_mesh"/>
        </body>

    </body>
  </body>

</worldbody>

- Specifying control method (torque or position)
<actuator>
  <motor name="motor1" joint="joint1"/>
  <motor name="motor2" joint="joint2"/>
</actuator>

<actuator>
  <position name="motor1" joint="joint1"/>
  <position name="motor2" joint="joint2"/>
</actuator>

- Matching coordinate frames (position and quaternian)

<body name="link0" pos="0 0 0.1705" quat="1 0 0 0">

- Motor parameters (very important - increases accuracy of model)

<joint name="joint1" type="hinge" axis="0 1 0" pos="0 0 0"
frictionloss="" damping="" armature=""/>

<geom type="mesh" mesh="link1_mesh" rgba="0.85 0.7 ..."
density="1000"/>

- Gymnasium Environment: the environment in which the model, accounting for all physical properties, will repeatedly trial and error until goal is reached
