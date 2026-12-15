# 6. Runbook — Track 3 PID v5.2

## Prerequisites

- Ubuntu 22.04 and ROS 2 Humble.
- AutoDRIVE Unity Track 3 simulator.
- The official `autodrive_f1tenth` ROS 2 bridge installed in `~/autodrive_ws`.
- Python dependencies from the repository's `requirements.txt`.

The repository is expected at:

```text
~/autodrive_ws/src/Final-Project-of-Autonomous-Vehicles
```

## 1. Install project data and build the PID package

```bash
cd ~/autodrive_ws
PROJECT_ROOT="$HOME/autodrive_ws/src/Final-Project-of-Autonomous-Vehicles"

mkdir -p maps waypoints
cp -rn "$PROJECT_ROOT/maps/." maps/
cp -rn "$PROJECT_ROOT/waypoints/." waypoints/

source /opt/ros/humble/setup.bash
source ~/autodrive_ws/venv/bin/activate
python3 -m pip install -r "$PROJECT_ROOT/requirements.txt"

colcon build --packages-select f1tenth_pid_controller
source ~/autodrive_ws/install/setup.bash
ros2 pkg executables f1tenth_pid_controller
```

Colcon discovers the ROS package at `controller/f1tenth_pid_controller/package.xml` inside the repository.

## 2. Start Unity and the official ROS bridge

Open the Track 3 Unity simulator and press Play.

In a terminal:

```bash
source /opt/ros/humble/setup.bash
source ~/autodrive_ws/install/setup.bash
ros2 run autodrive_f1tenth autodrive_incoming_bridge
```

In a second terminal:

```bash
source /opt/ros/humble/setup.bash
source ~/autodrive_ws/install/setup.bash
ros2 run autodrive_f1tenth autodrive_outgoing_bridge
```

## 3. Start the Track 3 TF broadcaster

In another terminal:

```bash
source /opt/ros/humble/setup.bash
source ~/autodrive_ws/install/setup.bash
ros2 run f1tenth_pid_controller track3_tf_broadcaster
```

Check that the transform exists before starting the car:

```bash
timeout 5s ros2 run tf2_ros tf2_echo map f1tenth_1
```

## 4. Test 1 — 10 laps without collision

Start the ROS bag recorder first in a separate terminal if you need a new recording (see [ROS bag instructions](05-rosbag.md)).

In the controller terminal:

```bash
source /opt/ros/humble/setup.bash
source ~/autodrive_ws/venv/bin/activate
source ~/autodrive_ws/install/setup.bash

PROJECT_ROOT="$HOME/autodrive_ws/src/Final-Project-of-Autonomous-Vehicles"

ros2 launch f1tenth_pid_controller pid_control_launch.py \
  params_file:="$PROJECT_ROOT/controller/f1tenth_pid_controller/config/pid_track3_v5_2.yaml" \
  waypoints_csv_path:="$HOME/autodrive_ws/waypoints/Track3_FBX_Corrected_Velocity_Profile.csv" \
  max_laps:=10
```

The node logs each completed lap and the best lap. After 10 laps it publishes zero throttle and steering commands.

## 5. Test 2 — fastest single lap

Reset Unity to the same starting pose. Use the same controller with a one-lap limit:

```bash
source /opt/ros/humble/setup.bash
source ~/autodrive_ws/venv/bin/activate
source ~/autodrive_ws/install/setup.bash

PROJECT_ROOT="$HOME/autodrive_ws/src/Final-Project-of-Autonomous-Vehicles"

ros2 launch f1tenth_pid_controller pid_control_launch.py \
  params_file:="$PROJECT_ROOT/controller/f1tenth_pid_controller/config/pid_track3_v5_2.yaml" \
  waypoints_csv_path:="$HOME/autodrive_ws/waypoints/Track3_FBX_Corrected_Velocity_Profile.csv" \
  max_laps:=1
```

Record the completed lap time from the controller log and the video. The one-lap mode is parameterized in code but must be run in the simulator to produce its own verified result.

## 6. Record ROS bag

Start this in a separate terminal after the bridges are publishing and before the controller starts:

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

## 7. Offline planning and smoothing

Run from `~/autodrive_ws` after installing the Python requirements:

```bash
PROJECT_ROOT="$HOME/autodrive_ws/src/Final-Project-of-Autonomous-Vehicles"
python3 "$PROJECT_ROOT/mapping/verify_planning_grid.py"
python3 "$PROJECT_ROOT/path_planning/track3_fbx_dijkstra_full.py"
python3 "$PROJECT_ROOT/path_smoothing/track3_fbx_smoothing.py"
python3 "$PROJECT_ROOT/path_smoothing/track3_velocity_profile.py"
```

The velocity-profile script reads the supplied optimized loop. The final corrected controller CSV is retained as a supplied artifact.

## Important

- Run only one controller instance at a time.
- Reset the simulator to the same spawn before each test.
- Confirm that IPS, IMU, TF and the waypoint CSV are available before enabling motion.
- This PID controller uses pose feedback and does not implement LiDAR collision avoidance. Collision-free completion must be confirmed visually/in simulator ground truth.
- The original FBX-to-map generation source is still missing from this repository.
