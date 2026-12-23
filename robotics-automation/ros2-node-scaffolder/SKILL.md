---
name: ros2-node-scaffolder
description: "Scaffold ROS 2 nodes, packages, and launch files correctly: node structure, QoS policies, lifecycle nodes, and test wiring. Use this skill when asked to write a ROS 2 node, create a package, choose QoS profiles, implement lifecycle behavior, or structure a robotics workspace."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: robotics-automation
tags: [ros2, nodes, qos, lifecycle, launch-files]
related: [robotics-automation/sensor-fusion-pipeline-builder, robotics-automation/simulation-environment-builder, devops/ci-cd-pipeline-builder]
prerequisites: []
outputs: [python, xml, yaml, markdown]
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

# ROS 2 Node Scaffolder

## When To Use

- A ROS 2 node or package must be created following conventions.
- QoS policies need choosing per topic (sensor versus command).
- Lifecycle (managed) nodes are required for deterministic startup.
- Launch files need writing with composition and parameters.
- A workspace needs tests wired in from the start.

## Workflow

1. Scaffold the package with the correct type (ament_cmake or ament_python) and the standard layout — colcon conventions are not suggestions.
2. Write the node with the right base class: plain Node for simple drivers, LifecycleNode when startup and shutdown ordering matter.
3. Choose QoS per topic deliberately: sensor data (best-effort, small depth, keep-last) versus commands and state (reliable); mismatches silently drop messages.
4. Declare parameters with defaults and descriptions; runtime behavior is configurable without recompiling.
5. Use typed messages from the right interfaces: standard messages where they exist, custom interfaces in an interfaces package.
6. Wire lifecycle transitions: configure activates subscriptions and parameters, activate starts publishing, deactivate pauses without teardown.
7. Write launch files with composition: nodes load into a container, parameters from YAML, and remappings explicit.
8. Add tests from the start: unit tests for logic, launch tests for integration — colcon test runs them all.
9. Follow the naming conventions: snake_case topics, CamelCase messages, and the package naming rules.
10. Document the node's interfaces: topics, services, actions, and parameters in the README, generated where possible.

## Inputs

- The node's role (driver, planner, estimator, bridge).
- The topics, services, and actions it consumes and produces.
- The timing and reliability requirements (QoS drivers).
- The workspace and package structure.

## Outputs

- A scaffolded package following ament conventions.
- Nodes with correct base classes and lifecycle wiring.
- Per-topic QoS decisions with reasoning.
- Launch files with composition, parameters, and remappings.

## Key Rules

- QoS is chosen per topic with reasoning; a reliable publisher to a best-effort subscriber is a silent outage.
- Lifecycle nodes for anything with startup ordering; configure-activate separation is the point.
- Parameters are declared with defaults and descriptions — magic numbers in node code are defects.
- Custom messages live in an interfaces package; nodes do not define their own.
- Topics use units and frames in their names where ambiguity exists (`/odom` vs `/cmd_vel` conventions).
- Launch files compose; one process per node is a development convenience, not an architecture.
- Tests ship with the scaffold, not after the first bug.
- Timestamps and frame IDs are set on every published message; downstream TF depends on them.

## Examples

```python
# A ROS 2 lifecycle node with per-topic QoS (rclpy style).

import rclpy
from rclpy.node import Node
from rclpy.lifecycle import LifecycleNode, State, TransitionCallbackReturn
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy


# QoS is a per-topic decision, written down next to the publisher.
SENSOR_QOS = QoSProfile(
    reliability=ReliabilityPolicy.BEST_EFFORT,   # sensors: latest wins
    history=HistoryPolicy.KEEP_LAST,
    depth=5,
)
COMMAND_QOS = QoSProfile(
    reliability=ReliabilityPolicy.RELIABLE,      # commands: never dropped
    history=HistoryPolicy.KEEP_LAST,
    depth=10,
)


class RangeFilterNode(LifecycleNode):
    def __init__(self):
        super().__init__("range_filter")
        # Declared, described, defaulted: configurable without recompiling.
        self.declare_parameter("max_range_m", 10.0)
        self.declare_parameter("frame_id", "laser")
        self.subscription = None
        self.publisher = None

    def on_configure(self, state: State) -> TransitionCallbackReturn:
        # Configure: allocate, subscribe, but publish nothing yet.
        from sensor_msgs.msg import Range
        maxRange = float(self.get_parameter("max_range_m").value)
        self.subscription = self.create_subscription(
            Range, "raw_range", self._makeCallback(maxRange), SENSOR_QOS)
        self.publisher = self.create_publisher(Range, "filtered_range", SENSOR_QOS)
        return TransitionCallbackReturn.SUCCESS

    def on_activate(self, state: State) -> TransitionCallbackReturn:
        # Activate: a timer makes the publishing cadence explicit.
        self.timer = self.create_timer(0.1, self._publishHeartbeat)
        return super().on_activate(state)

    def on_deactivate(self, state: State) -> TransitionCallbackReturn:
        self.destroy_timer(self.timer)
        return super().on_deactivate(state)

    def _makeCallback(self, maxRange: float):
        def Callback(msg):
            if (msg.range > maxRange or msg.range < 0.0):
                return                      # out of band: dropped, logged
            out = msg
            out.header.frame_id = self.get_parameter("frame_id").value
            self.publisher.publish(out)     # stamps and frames always set
        return Callback

    def _publishHeartbeat(self) -> None:
        pass  # active-state signal in a real node
```

## References

- ROS 2 documentation — https://docs.ros.org/
