---
name: simulation-environment-builder
description: "Set up robotics simulation environments: Gazebo or Isaac worlds, sensor simulation, physics tuning, and domain randomization for sim-to-real transfer. Use this skill when asked to set up a robot simulation, build Gazebo worlds, simulate sensors realistically, tune physics, or use domain randomization before hardware deployment."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: robotics-automation
tags: [simulation, gazebo, domain-randomization, sensor-simulation, sim-to-real]
related: [robotics-automation/ros2-node-scaffolder, robotics-automation/edge-ai-model-optimizer, robotics-automation/sensor-fusion-pipeline-builder]
prerequisites: []
outputs: [xml, yaml, python, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Simulation Environment Builder

## When To Use

- Robot software must be tested in simulation before hardware.
- A simulation world needs building (Gazebo, Isaac, MuJoCo).
- Simulated sensors must approximate the real ones.
- Domain randomization is planned for sim-to-real transfer.
- Physics parameters need tuning for stable, meaningful simulation.

## Workflow

1. Choose the simulator for the job: Gazebo for ROS-native integration, Isaac for GPU-parallel rendering and physics, MuJoCo for contact-rich dynamics.
2. Build the world from measurement: real dimensions, masses, and friction where known; invented worlds validate invented software.
3. Configure sensor simulation to match reality: noise models, update rates, and field of view from the datasheets, not the defaults.
4. Tune the physics honestly: solver iterations, time step, and contact parameters — stability at the cost of realism is documented as such.
5. Wire the same interfaces as the real robot: the software cannot tell simulation from hardware — that is the entire point.
6. Start domain randomization focused: randomize the parameters that will vary in reality (friction, mass, latency, sensor noise) with ranges from measurement.
7. Automate scenario generation: scripted test cases with success criteria — a simulation without automated scenarios is a demo.
8. Validate simulation against hardware: run the same test in both; the gap is measured and shrinks deliberately.
9. Run CI in simulation: smoke tests per commit, scenario suites nightly.
10. Track the sim-to-real transfer: policies and controllers validated in randomized simulation carry their validation report to hardware.

## Inputs

- The robot's model (URDF or USD) and its sensors.
- The target environment and its physical properties.
- The tasks or scenarios to test.
- Hardware availability for validation.

## Outputs

- A simulator setup with the world and robot model.
- Sensor simulation configured from datasheets.
- Physics configuration with documented trade-offs.
- Domain randomization ranges and automated scenario suites.

## Key Rules

- The software stack is identical in simulation and hardware; if it can tell the difference, the interface is wrong.
- Sensor models carry datasheet noise and rates; perfect simulated sensors validate nothing.
- Physics stability purchased with realism is documented — silent approximations become hardware surprises.
- Domain randomization covers what actually varies, with ranges from measurement, not imagination.
- Scenarios are automated with success criteria; manual testing in simulation is a demo, not a test.
- The sim-to-real gap is measured by running the same scenario in both.
- Simulation runs in CI: smoke per commit, scenarios nightly.
- Randomization seeds are controlled: a stochastic test suite without reproducibility is weather.

## Examples

```yaml
# Domain randomization configuration for sim-to-real transfer.
randomization:
  seed_control: true              # every run reproducible from its seed
  parameters:
    # Ranges from MEASUREMENT on the real platform, not imagination.
    floor_friction:   {distribution: uniform, min: 0.35, max: 0.65,
                       source: "measured on 3 floor types"}
    payload_mass_kg:  {distribution: uniform, min: 0.0, max: 2.5,
                       source: "spec sheet tolerance"}
    imu_noise_density:{distribution: uniform, min: 1.8e-4, max: 2.4e-4,
                       source: "IMU datasheet revision B"}
    camera_latency_ms:{distribution: uniform, min: 8, max: 35,
                       source: "USB capture measurements"}
    wheel_slip:       {distribution: uniform, min: 0.0, max: 0.15,
                       source: "track testing"}
  lighting:
    enabled: true
    intensity_range: [0.3, 1.4]   # indoor-to-outdoor transfer
    shadows: randomized

scenarios:
  - name: "dock-navigation"
    success_criteria: "docking error < 2cm, zero collisions, under 60s"
    runs_per_config: 20
    randomize: true
  - name: "obstacle-avoidance-corridor"
    success_criteria: "zero collisions, progress > 90% of corridor"
    runs_per_config: 50
  - name: "sensor-dropout-recovery"
    success_criteria: "recovers within 2s of 500ms lidar dropout"

ci:
  smoke: "dock-navigation, 3 runs, no randomization"
  nightly: "all scenarios, full randomization, 20 seeds each"

sim_to_real:
  validation: "same scenarios on hardware; gap reported per criterion"
  gate: "policy ships to hardware only with >= 90% sim success and measured gap"
```
