# 4. Autonomous Control (10 points)

## Main controller

The final controller is the user's ROS 2 PID v5.2 package:

- `controller/f1tenth_pid_controller/f1tenth_pid_controller/pid_controller_node.py`
- Parameters: `controller/f1tenth_pid_controller/config/pid_track3_v5_2.yaml`
- Launch file: `controller/f1tenth_pid_controller/launch/pid_control_launch.py`
- TF source: `track3_tf_broadcaster.py`

## State and transform

The TF broadcaster subscribes to:

- `/autodrive/f1tenth_1/ips` for vehicle position.
- `/autodrive/f1tenth_1/imu` for orientation.

It publishes the `map -> f1tenth_1` transform consumed by the controller. The controller reads the Track 3 trajectory CSV and publishes steering and throttle commands to the AutoDRIVE bridge topics.

## Steering

Steering uses Pure Pursuit. The controller selects a lookahead point based on the current estimated speed, transforms that point into the vehicle frame, and computes the steering angle using the wheelbase geometry. Steering is constrained by the configured maximum angle and steering-rate limiter.

## Speed control

The target speed is reduced according to path curvature and, when present, the velocity profile stored in the CSV. The throttle command combines feedforward with a PID correction based on the speed-estimation error. The speed PID is updated only when a fresh pose arrives, avoiding repeated integration of stale measurements. Throttle magnitude and rate are limited.

## Fault handling and lap timing

The node publishes zero commands if the required transform is unavailable or stale. It tracks completed laps, logs each lap time and the best lap, and automatically publishes zero commands after the configured `max_laps`.

The same controller supports both assignment tests:

- Test 1: `max_laps:=10` (default).
- Test 2: `max_laps:=1` (single-lap timing).

The controller does not subscribe to a collision-event topic or perform LiDAR-based collision avoidance. The “10 laps without collision” requirement must therefore be demonstrated and checked in the simulator/video.

This description reflects the supplied PID v5.2 source and parameter file; no claim is made that the one-lap mode has been independently re-run after this repository packaging change.
