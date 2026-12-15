# 6. Runbook — Track 3 PID v5.2

## Prerequisites

- Ubuntu 22.04 and ROS 2 Humble.
- AutoDRIVE Unity Track 3 simulator.
- Official `autodrive_f1tenth` ROS 2 bridge installed in the workspace.
- Python dependencies from the repository's `requirements.txt`.

The repository is expected at:

```text
~/autodrive_ws/src/Final-Project-of-Autonomous-Vehicles
```

## 1. Install project data and build the PID package

```bash
cd ~/autodrive_ws
PROJECT=~/autodrive_ws/src/Final-Project-of-Autonomous-Vehicles

mkdir -p maps waypoints
cp -rn "$PROJECT/maps/." maps/
cp -rn "$PROJECT/waypoints/." waypoints/

source /opt/ros/humble/setup.bash
colcon build --packages-select f1tenth_pid_controller
source ~/autodrive_ws/install/setup.bash
```

If the package is not discovered, confirm that the repository is under `~/autodrive_ws/src` and that the package manifest exists at `controller/f1tenth_pid_controller/package.xml`.

## 2. Start simulator, bridge and TF

Start the AutoDRIVE Unity simulator. In a terminal with the ROS environment sourced, start the official bridge using the launch file installed by your bridge package.

In another terminal:

```bash
source /opt/ros/humble/setup.bash
source ~/autodrive_ws/install/setup.bash
ros2 run f1tenth_pid_controller track3_tf_broadcaster
```

Check that `/tf` contains `map -> f1tenth_1` before starting the PID node:

```bash
ros2 run tf2_ros tf2_echo map f1tenth_1
```

## 3. Test 1 — 10 laps

In a new terminal:

```bash
source /opt/ros/humble/setup.bash
source ~/autodrive_ws/install/setup.bash
ros2 launch f1tenth_pid_controller pid_control_launch.py \
  params_file:=$PROJECT/controller/f1tenth_pid_controller/config/pid_track3_v5_2.yaml \
  waypoints_csv_path:=$HOME/autodrive_ws/waypoints/Track3_FBX_Corrected_Velocity_Profile.csv \
  max_laps:=10
```

The node logs each completed lap and best lap. After 10 laps it publishes zero throttle and steering commands.

## 4. Test 2 — fastest single lap

Reset the simulator to the same starting pose and use the same controller with a one-lap limit:

```bash
ros2 launch f1tenth_pid_controller pid_control_launch.py \
  params_file:=$PROJECT/controller/f1tenth_pid_controller/config/pid_track3_v5_2.yaml \
  waypoints_csv_path:=$HOME/autodrive_ws/waypoints/Track3_FBX_Corrected_Velocity_Profile.csv \
  max_laps:=1
```

The controller stops after one completed lap. Record the lap time from the controller log and video. The one-lap mode is parameterized in code but must be run in the simulator to produce its own verified result.

## 5. Record ROS bag

Start before the controller in a separate terminal:

```bash
source /opt/ros/humble/setup.bash
ros2 bag record -o ~/autodrive_ws/track3_test1 \
  /tf /tf_static \
  /autodrive/f1tenth_1/ips \
  /autodrive/f1tenth_1/imu \
  /autodrive/f1tenth_1/lidar \
  /autodrive/f1tenth_1/steering_command \
  /autodrive/f1tenth_1/throttle_command
```

Press Ctrl+C after the run. Keep `metadata.yaml` and the `.db3` file together when sharing the bag.

## 6. Offline planning and smoothing

Run from `~/autodrive_ws` after installing the Python requirements:

```bash
python3 mapping/verify_planning_grid.py
python3 path_planning/track3_fbx_dijkstra_full.py
python3 path_smoothing/track3_fbx_smoothing.py
python3 path_smoothing/track3_velocity_profile.py
```

The velocity-profile script reads the supplied optimized loop. The final corrected controller CSV is retained as a supplied artifact.

## Important

- Run only one controller instance at a time.
- Reset the simulator to the same spawn before each test.
- Confirm TF and the waypoint CSV are available before enabling motion.
- This controller uses pose feedback and does not implement LiDAR collision avoidance. Collision-free completion must be confirmed visually/in simulator ground truth.
- The original FBX-to-map generation source is still missing from this repository.
