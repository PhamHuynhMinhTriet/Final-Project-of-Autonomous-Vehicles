# 4. Autonomous Control — Pure Pursuit and PID v5.2

[Previous: Smoothing](03-path-smoothing.md) | [Project home](../README.md) | [Next: ROS bag](05-rosbag.md)

## Project Description

The ROS 2 controller tracks the final 714-waypoint closed trajectory and publishes normalized steering and throttle commands to AutoDRIVE. It uses geometric Pure Pursuit steering and feedforward plus a PID speed-correction framework.

## Learning Objectives

- Understand the pose feedback and the CSV path source.
- Calculate steering from a lookahead point.
- Explain speed feedback, configuration and safety limits.
- Measure lap times and stop automatically.

# 1. Controller Package

| File | Purpose |
|---|---|
| [pid_controller_node.py](../controller/f1tenth_pid_controller/f1tenth_pid_controller/pid_controller_node.py) | Control algorithms and lap timer |
| [pid_track3_v5_2.yaml](../controller/f1tenth_pid_controller/config/pid_track3_v5_2.yaml) | Track-specific parameters |
| [pid_control_launch.py](../controller/f1tenth_pid_controller/launch/pid_control_launch.py) | Launch with parameters, CSV and lap limit |
| [track3_tf_broadcaster.py](../controller/f1tenth_pid_controller/f1tenth_pid_controller/track3_tf_broadcaster.py) | Optional pose TF source |

# 2. Verify the State and TF

The controller looks up `map -> f1tenth_1`. The bridge may publish this transform directly. If it does not, the optional broadcaster uses IPS position and IMU orientation. Do not run two broadcasters for the same transform.

```bash
timeout 5s ros2 run tf2_ros tf2_echo map f1tenth_1
```

The controller publishes:

- `/autodrive/f1tenth_1/steering_command`
- `/autodrive/f1tenth_1/throttle_command`

# 3. Steering — Pure Pursuit

The nearest waypoint is found first. A forward target is selected using the configured lookahead distance. Indices wrap around the closed path.

```text
lookahead = max(min_lookahead_m, lookahead_speed_gain * estimated_speed)
steering_angle = atan2(2 * wheelbase * sin(alpha), Ld)
```

Here alpha is the angle from the vehicle's heading to the target, and Ld is the distance to that target. The steering angle and rate are limited before publication.

# 4. Speed — Feedforward and PID Correction

For the active velocity CSV, the controller uses:

```python
target_speed = min(self.base_speed, self.path_velocity[idx])
speed_error = target_speed - self._speed_estimate
throttle_ff = self.throttle_ff_per_mps * target_speed
throttle_raw = throttle_ff + self._last_pid_correction
```

The velocity profile overrides the alternative curvature-based runtime target. The speed estimate comes from displacement over recent timestamped poses. PID correction is updated only on new pose data.

## 4.1. Main Track 3 Parameters

| Parameter | v5.2 value |
|---|---:|
| control_frequency | 10 Hz |
| wheelbase_m | 0.33 m |
| min_lookahead_m | 0.8 m |
| base_speed | 0.6 m/s |
| kp_speed | 0.05 |
| ki_speed / kd_speed | 0 / 0 |
| throttle_feedforward_per_mps | 0.04 |
| max_throttle | 0.035 |
| max_throttle_rate | 0.05 |
| max_tf_age_sec | 0.6 s |
| max_laps | 10 |

Although the implementation supports PID, v5.2 enables only the proportional correction for speed. Its conservative target and throttle limits prioritize stable driving.

# 5. Execute the Two Tests

Use the launch sequence in the [runbook](06-runbook.md).

- Test 1: `max_laps:=10` — endurance.
- Test 2: `max_laps:=1` — single-lap timing with the same parameters.

The one-lap mode must be tested separately; changing the lap limit does not optimize speed.

## 5.1. Understand the Console Output

| Field | Meaning |
|---|---|
| idx | Nearest waypoint index |
| e_y / e_head | Signed lateral error (m) / heading error (rad) |
| steer_cmd | Normalized steering command |
| v_est / v_target | Estimated / target speed (m/s) |
| curv | Evaluated forward curvature (1/m) |
| thr / ff / pid | Throttle, feedforward and correction |
| age | Prediction age; zero when latency compensation is disabled |
| lap | Number of recorded completed laps |

## 5.2. Safety and Lap Timing

The node cuts commands if TF is missing or stale and after the configured lap limit. A lap is counted on leaving and re-entering the start region after a minimum time; first-lap timing begins at controller startup, so verify the actual start crossing when comparing times.

No LiDAR collision avoidance or collision-event subscription is implemented. The demonstration video must establish collision-free driving. The source has not been independently rebuilt after packaging.

## Technical References

- [Reference PID controller](https://github.com/shirleyesquibel53/f1tenth_pid_controller)
- [ROS 2 Humble TF2 documentation](https://docs.ros.org/en/humble/Concepts/Intermediate/About-Tf2.html)
