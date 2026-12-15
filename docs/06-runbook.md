# 6. Reproduction (Unity simulation only)

Prerequisites: Ubuntu 22.04, ROS 2 Humble, the AutoDRIVE Track 3
Unity simulator, the official `autodrive_f1tenth` ROS 2 bridge,
Nav2 map server, and a Python environment with the libraries in
[`requirements.txt`](../requirements.txt). The original workspace
path is `~/autodrive_ws`; controller scripts use this path.
Install the official bridge separately; its source package is
not duplicated in this repository. Do not run on a physical vehicle.

Install the Python libraries in the project environment:

```bash
python3 -m pip install -r requirements.txt
```

ROS packages (`rclpy`, `tf2_ros`, Nav2, message definitions and
the AutoDRIVE bridge) must be installed through ROS 2 / the
official bridge package, not with pip. Confirm the bridge is
available before starting:

```bash
source /opt/ros/humble/setup.bash
source ~/autodrive_ws/install/setup.bash
ros2 pkg executables autodrive_f1tenth
```

Copy the final `scripts/`, `maps/`, `waypoints/`, `mapping/`,
`path_planning/` and `path_smoothing/` directories into a
compatible workspace at `~/autodrive_ws` (do not overwrite a
working installation without backup). Start Unity, the ROS
bridge, map server, static transform, then the map lifecycle and
Path publisher. Use this environment in each ROS terminal:

```bash
cd ~/autodrive_ws
source /opt/ros/humble/setup.bash
source ~/autodrive_ws/venv/bin/activate
source ~/autodrive_ws/install/setup.bash
export ROS_DOMAIN_ID=10 ROS_LOCALHOST_ONLY=1
```

## Optional offline map and trajectory processing

Run these from `~/autodrive_ws` after installing the Python
libraries. They regenerate/check intermediate artifacts; the
final corrected controller trajectory remains a supplied file.

```bash
python3 mapping/verify_planning_grid.py
python3 path_planning/track3_fbx_dijkstra_full.py
python3 path_smoothing/track3_fbx_smoothing.py
# Reads the supplied Track3_FBX_Optimized_Loop.csv:
python3 path_smoothing/track3_velocity_profile.py
```

Separate terminals for the simulator:

```bash
# Official AutoDRIVE bridge (installed separately)
ros2 launch autodrive_f1tenth simulator_bringup_headless.launch.py
# Map server
ros2 run nav2_map_server map_server --ros-args -p yaml_filename:=$HOME/autodrive_ws/maps/Track3_FBX_Map_candidate.yaml -p frame_id:=track3_map -p use_sim_time:=false
# Lifecycle (configure only if unconfigured; activate only if inactive)
ros2 lifecycle get /map_server
ros2 lifecycle set /map_server configure
ros2 lifecycle set /map_server activate
# Static map transform
ros2 run tf2_ros static_transform_publisher --x 0 --y -0.001 --z -0.007 --roll -0.031398 --pitch 0 --yaw 0 --frame-id track3_map --child-frame-id map
# Path publisher for endurance ROS bag capture
python3 -u scripts/track3_rosbag_path_publisher_v848.py
```

Reset Unity to the original spawn before each test. Check that
no previous controller or recorder is active and that the map
and Path topic are ready. Run one test at a time in a controller
terminal with the environment above. RViz may remain off for
endurance. Start screen recording before motion.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
# Test 1: endurance with automatic ROS bag recording
python3 -u scripts/run_track3_v848_10laps_stable.py
```

After resetting Unity to the original spawn:

```bash
# Test 2: fastest race, original V848 and timer
set -o pipefail
python3 -u scripts/track3_integrated_controller_v848.py 2>&1 | python3 -u scripts/track3_race_timer_v76.py v848 | tee "track3_v848_final_$(date +%Y%m%d_%H%M%S).log"
```

Do not start standalone acquisition or full-lap controllers
concurrently. Preserve the original successful data before
running another test. These instructions are based on the
recorded project environment; clean-machine reproduction has
not been independently tested.
