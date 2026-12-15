# f1tenth_pid_controller — PID v5.2

ROS 2 Humble package for the Track 3 vehicle.

Executables:
- `pid_controller_node`: Pure Pursuit steering and feedforward + PID speed control.
- `track3_tf_broadcaster`: publishes `map -> f1tenth_1` from AutoDRIVE IPS and IMU.

Launch modes:
- `max_laps:=10`: Test 1 endurance.
- `max_laps:=1`: Test 2 one-lap timing.

Default parameters are in `config/pid_track3_v5_2.yaml`.
