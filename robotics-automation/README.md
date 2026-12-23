# 🦾 Robotics & Automation

> Robots that ship: ROS 2 conventions, sensor fusion with honest math, simulation with domain randomization, and edge deployment optimization.
> This theme contains **4 skills**. Each skill folder holds a `SKILL.md` whose YAML frontmatter
> declares `name`, `description`, `difficulty`, `tags`, and `related` — load any skill on demand and
> follow its `related` pointers when a task chains.

## Theme Overview

The `robotics-automation/` theme holds 4 independent skills. Skills are loaded on demand: the maestro routes
the task here when it matches this theme's domain, then the skill's `SKILL.md` takes over with its
own workflow, inputs, outputs, key rules, and runnable examples. Nothing here requires installing
anything — the skills are instructions an agent follows, not packages it imports.

## Quick Start

1. Locate the skill that matches your task in the table below.
2. Open `<skill-folder>/SKILL.md` and read the YAML frontmatter first.
3. Confirm `description`, `difficulty`, and `prerequisites` fit the task.
4. Read the body in full — especially **Key Rules**, which carries the non-negotiables.
5. Follow the workflow top to bottom; the **Examples** section shows the expected shape.
6. When the task chains beyond this theme, follow the `related` pointers.

## Skills

| # | Skill | Description | Difficulty | Tags | Related |
|---|------|-------------|------------|------|---------|
| 1 | [`edge-ai-model-optimizer`](edge-ai-model-optimizer/SKILL.md) | Optimize AI models for edge deployment: quantization, pruning, operator fusion, and latency benchmarking on target hardware | advanced | `edge-deployment`, `quantization`, `pruning`, `onnx` | `inference-pipeline-builder`, `simulation-environment-builder` |
| 2 | [`ros2-node-scaffolder`](ros2-node-scaffolder/SKILL.md) | Scaffold ROS 2 nodes, packages, and launch files correctly: node structure, QoS policies, lifecycle nodes, and test wiring | advanced | `ros2`, `nodes`, `qos`, `lifecycle` | `sensor-fusion-pipeline-builder`, `simulation-environment-builder` |
| 3 | [`sensor-fusion-pipeline-builder`](sensor-fusion-pipeline-builder/SKILL.md) | Build multi-sensor fusion pipelines: Kalman filter families, timestamp synchronization, frame transforms, and outlier rejection for IMU, GPS, lidar, and camera data | advanced | `sensor-fusion`, `kalman-filter`, `synchronization`, `coordinate-frames` | `ros2-node-scaffolder`, `reproducible-experiment-runner` |
| 4 | [`simulation-environment-builder`](simulation-environment-builder/SKILL.md) | Set up robotics simulation environments: Gazebo or Isaac worlds, sensor simulation, physics tuning, and domain randomization for sim-to-real transfer | advanced | `simulation`, `gazebo`, `domain-randomization`, `sensor-simulation` | `ros2-node-scaffolder`, `edge-ai-model-optimizer` |

## Difficulty Breakdown

Across **4** skills in this theme, the difficulty distribution is:

- **Beginner** — 0 skill(s)
- **Intermediate** — 0 skill(s)
- **Advanced** — 4 skill(s)

Beginner skills are safe to load cold. Intermediate skills assume familiarity with the theme's domain.
Advanced skills expect the operator to have read the prerequisites first.

## Skill Chains in This Theme

Skills rarely run in isolation. The chains below are the natural sequences inside this theme:

- **`ros2-node-scaffolder` → `sensor-fusion-pipeline-builder` → `simulation-environment-builder`**
- **`simulation-environment-builder` → `edge-ai-model-optimizer`**

## Back to Master

← [Back to SkillStack README](../README.md)
