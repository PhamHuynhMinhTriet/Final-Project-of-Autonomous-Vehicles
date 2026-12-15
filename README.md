# AutoDRIVE F1TENTH — Track 3 Autonomous Racing

ROS 2 Humble + AutoDRIVE Unity simulator. This repository is organized around the four assessed technical parts: Mapping, Path Planning, Path Smoothing, and Control.

## Assessment structure

| Part | Main source / evidence |
|---|---|
| Mapping (10) | `maps/`, `mapping/verify_planning_grid.py`, [mapping notes](docs/01-mapping.md) |
| Path Planning (10) | `path_planning/track3_fbx_dijkstra_full.py`, [planning notes](docs/02-path-planning.md) |
| Path Smoothing (10) | `path_smoothing/track3_fbx_smoothing.py`, `path_smoothing/track3_velocity_profile.py`, [smoothing notes](docs/03-path-smoothing.md) |
| Control (10) | ROS 2 PID v5.2 package in `controller/f1tenth_pid_controller/`, [control notes](docs/04-control.md) |

## Controller and the two tests

The project uses one PID v5.2 controller with a configurable lap limit:

- **Test 1 — endurance:** launch with `max_laps:=10`. The controller records each lap time, tracks the best lap, and publishes zero commands after lap 10.
- **Test 2 — fastest lap:** launch the same controller with `max_laps:=1`. It stops after one completed lap; use the recorded lap time as the single-lap result.

This keeps one controller implementation instead of maintaining two large, duplicated controller codebases. The default remains 10 laps.

## Demonstration and recorded data

- [Project demonstration video](https://youtu.be/O_Qx3UI3dBI)
- [ROS bag recordings — Google Drive](https://drive.google.com/drive/u/2/folders/1F7oqfcxfNYQXqNkDvdumoMUDKBw46IeZ)

The ROS bag folder is the location for the actual `.db3` and `metadata.yaml` files. See [ROS bag instructions](docs/05-rosbag.md).

## Main project data

- Occupancy map: `maps/Track3_FBX_Map_candidate.pgm` and `.yaml`
- Planning grids: `maps/Track3_FBX_Planning_Grid.npz`, `maps/Track3_FBX_Planning_Loop.npz`
- Raw Dijkstra loop: `waypoints/Track3_FBX_Dijkstra_Full_Raw.csv`
- Smoothed loop: `waypoints/Track3_FBX_Smoothed_Loop.csv`
- Optimized loop: `waypoints/Track3_FBX_Optimized_Loop.csv`
- Final controller trajectory: `waypoints/Track3_FBX_Corrected_Velocity_Profile.csv`

## Reproduction

See [the runbook](docs/06-runbook.md) for installation, build, launch, test, and rosbag commands.

Python dependencies for the offline planning/smoothing scripts are in [requirements.txt](requirements.txt). ROS 2 and the official AutoDRIVE bridge are external prerequisites.

## Important scope notes

- The repository contains the generated occupancy map and a planning-grid consistency checker. The original FBX-to-occupancy-map/SLAM generation source is not currently included; the checker does not replace that source.
- The final corrected trajectory CSV is supplied as an artifact. The script that generated the intermediate optimized loop and the final correction is not included.
- The PID v5.2 controller uses TF/IPS/IMU-derived pose and does not subscribe to a simulator collision-event topic. Collision-free performance must be supported by the simulator video/ground-truth evidence, not inferred from controller logs alone.
- The code has not been independently rebuilt and tested on a clean machine after packaging.

## Repository layout

```text
mapping/                         map-grid verification
maps/                            occupancy map and planning grids
path_planning/                   Dijkstra global planner
path_smoothing/                  PCHIP smoothing and velocity profile
controller/f1tenth_pid_controller/
  f1tenth_pid_controller/        PID node and TF broadcaster
  config/                        PID v5.2 parameters
  launch/                        ROS 2 launch file
waypoints/                       raw, smoothed and final paths
figures/                         path visualizations
docs/                            explanations and runbook
results/                         map/path verification outputs
```
