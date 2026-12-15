# F1TENTH PID Controller — Track 3 v5.2

## Introduction

This ROS 2 Humble package follows the final Track 3 velocity-profile CSV using Pure Pursuit steering and feedforward plus speed feedback.

## Main Files

- [Controller node](f1tenth_pid_controller/f1tenth_pid_controller/pid_controller_node.py)
- [Track 3 v5.2 parameters](f1tenth_pid_controller/config/pid_track3_v5_2.yaml)
- [Launch file](f1tenth_pid_controller/launch/pid_control_launch.py)
- [Optional TF broadcaster](f1tenth_pid_controller/f1tenth_pid_controller/track3_tf_broadcaster.py)

## Usage

Follow the [installation and execution tutorial](../docs/06-runbook.md). Use `max_laps:=10` for endurance or `max_laps:=1` for single-lap timing. Both modes use the same controller and default parameters. Do not run the optional broadcaster if the bridge already supplies the vehicle TF.

## Algorithm and Parameters

See the [control tutorial](../docs/04-control.md) for the steering law, speed law, telemetry and parameter descriptions. The current YAML uses proportional speed correction (I and D gains are zero). The controller does not implement LiDAR collision avoidance.

[Project home](../README.md)
