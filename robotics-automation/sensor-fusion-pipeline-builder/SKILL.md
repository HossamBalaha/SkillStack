---
name: sensor-fusion-pipeline-builder
description: "Build multi-sensor fusion pipelines: Kalman filter families, timestamp synchronization, frame transforms, and outlier rejection for IMU, GPS, lidar, and camera data. Use this skill when asked to fuse IMU with GPS, implement an extended Kalman filter, synchronize sensor timestamps, or handle multi-sensor data with different rates and frames."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: robotics-automation
tags: [sensor-fusion, kalman-filter, synchronization, coordinate-frames, outlier-rejection]
related: [robotics-automation/ros2-node-scaffolder, ml-engineering/reproducible-experiment-runner, cloud-data-architecture/real-time-feature-engineer]
prerequisites: []
outputs: [python, markdown]
difficulty: advanced
estimated_tokens: 2000
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Sensor Fusion Pipeline Builder

## When To Use

- Multiple sensors must combine into one state estimate.
- An IMU plus GPS (or lidar) fusion filter needs implementing.
- Sensors run at different rates with unsynchronized clocks.
- Measurements arrive with outliers and need robust rejection.
- Coordinate frames and transforms need correct handling.

## Workflow

1. Define the state and its dynamics: position, velocity, orientation — the model determines the filter family (KF, EKF, UKF, or particle).
2. Model each sensor as a measurement equation: what it observes, in which frame, at what rate, and with what noise.
3. Handle time first: timestamp-based update ordering, interpolation or extrapolation to the update time — fusion with wrong time is confident nonsense.
4. Transform frames explicitly: every measurement is expressed in the state's frame through the calibrated transform chain; TF trees are respected.
5. Implement the prediction step from the dynamics (IMU-driven for inertial systems) and the update step per sensor arrival.
6. Tune the noise covariances from sensor datasheets, then from logged data; tuning is a measurement process, not a knob-turning session.
7. Add outlier rejection before the update: Mahalanobis gating with a chi-square threshold; a single GPS glitch should not teleport the estimate.
8. Handle the degenerate cases: GPS-denied periods, sensor dropouts, and observability gaps have defined behavior (covariance growth with alerts).
9. Log everything for tuning and diagnosis: raw measurements, innovations, and covariances at every step.
10. Validate against ground truth: RTK or motion-capture sessions quantify the fused estimate's accuracy honestly.

## Inputs

- The sensor suite with rates, noise characteristics, and mounting transforms.
- The platform dynamics model (or the motion assumptions).
- Synchronization information (hardware sync, software sync, or none).
- Ground-truth data for validation.

## Outputs

- A fusion filter with the model, prediction, and per-sensor updates.
- Timestamp ordering with interpolation policy per sensor.
- Frame transform handling through the calibrated chain.
- Gated outlier rejection and covariance-based dropout behavior.

## Key Rules

- Time is handled before geometry: updates ordered and aligned to timestamps; wall-clock order is not sensor order.
- Every measurement is transformed into the state frame through the explicit calibrated chain; implicit frames are latent bugs.
- Innovation gating rejects outliers before they touch the state; the threshold is chi-square-based, not vibes.
- Noise covariances are tuned from data and logged; the tuning process is documented and repeatable.
- Degenerate cases (dropout, GPS denial) grow the covariance and alert — never silently freeze or drift.
- The filter logs innovations and covariances; post-hoc tuning without logs is guessing with plots.
- Validation uses ground truth sessions; simulation-only tuning proves the simulator.
- The filter family follows the nonlinearity: linear KF, mild nonlinearity EKF, multimodal particle; each is a tool with a domain.

## Examples

```python
"""A linear Kalman filter core with gating and time ordering.

The 1D constant-velocity model generalizes: the update discipline
(gate, update, log) is the part that survives contact with real
multi-sensor systems.
"""

from dataclasses import dataclass, field
import math


@dataclass
class KalmanState:
    Mean: list
    Covariance: list


def Predict(state: KalmanState, transition: list, processNoise: list) -> KalmanState:
    # x' = F x ; P' = F P F^T + Q   (2x2 constant-velocity shown)
    F = transition
    x, P = state.Mean, state.Covariance
    newMean = [F[0][0] * x[0] + F[0][1] * x[1],
               F[1][0] * x[0] + F[1][1] * x[1]]
    P00 = F[0][0] * P[0][0] + F[0][1] * P[1][0]
    P01 = F[0][0] * P[0][1] + F[0][1] * P[1][1]
    P10 = F[1][0] * P[0][0] + F[1][1] * P[1][0]
    P11 = F[1][0] * P[0][1] + F[1][1] * P[1][1]
    newCovariance = [[P00 + processNoise[0][0], P01 + processNoise[0][1]],
                     [P10 + processNoise[1][0], P11 + processNoise[1][1]]]
    return KalmanState(newMean, newCovariance)


def MahalanobisGate(innovation: float, innovationVariance: float,
                    chiSquareThreshold: float = 3.841) -> bool:
    # 1-DOF 95% chi-square = 3.841; reject measurements outside the gate.
    if (innovationVariance <= 0):
        return False
    return (innovation * innovation / innovationVariance) <= chiSquareThreshold


def Update(state: KalmanState, measurement: float, measurementVariance: float,
           log: list = None) -> KalmanState:
    # H = [1, 0]: we observe position directly.
    H = [1.0, 0.0]
    x, P = state.Mean, state.Covariance
    innovation = measurement - (H[0] * x[0] + H[1] * x[1])
    innovationVar = H[0] * P[0][0] + H[1] * P[1][0] + measurementVariance
    if (not MahalanobisGate(innovation, innovationVar)):
        if (log is not None):
            log.append({"event": "gated", "innovation": round(innovation, 3)})
        return state                      # outlier rejected, state unchanged
    k0 = (P[0][0] * H[0] + P[0][1] * H[1]) / innovationVar
    k1 = (P[1][0] * H[0] + P[1][1] * H[1]) / innovationVar
    newMean = [x[0] + k0 * innovation, x[1] + k1 * innovation]
    newCovariance = [[(1 - k0 * H[0]) * P[0][0], (1 - k0 * H[0]) * P[0][1]],
                     [(1 - k1 * H[1]) * P[1][0], (1 - k1 * H[1]) * P[1][1]]]
    if (log is not None):
        log.append({"event": "update", "innovation": round(innovation, 3),
                    "gain": [round(k0, 4), round(k1, 4)]})
    return KalmanState(newMean, newCovariance)


def OrderByTimestamp(measurements: list) -> list:
    # Sensor order is timestamp order; arrival order is network gossip.
    return sorted(measurements, key=lambda m: m["timestamp"])


def DropoutBehavior(lastUpdateAge: float, maxAge: float) -> str:
    # Defined behavior for sensor loss: alert, never silently freeze.
    if (lastUpdateAge > maxAge):
        return "covariance-growing-alert"
    return "nominal"
```
