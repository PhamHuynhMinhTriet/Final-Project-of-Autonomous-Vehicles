# AutoDRIVE Track 3 — Autonomous Racing

Final project · ROS 2 Humble · Unity simulator only

This project combines an occupancy map, global path planning, path smoothing and an autonomous path-following controller. Two independently configured tests assess endurance and fastest completion time.

## Evaluation results

| Metric | Test 1 — 10-lap endurance | Test 2 — fastest lap |
|---|---:|---:|
| Controller | V848_10LAPS_STABLE | V848 |
| Completion | 10/10, PASS | 1/1, PASS |
| Best lap / full race time | 72.876381 s | 68.39 s |
| Total timed duration | 733.324314 s | 68.39 s |
| Peak measured velocity | 0.848 m/s | 1.142 m/s |
| Maximum cross-track error | 0.0176 m | 0.0129 m |
| Sensor pauses / path recoveries | 0 / 0 | 0 / 0 |
| Final velocity | 0 m/s | 0 m/s |
| Brake faults | None reported | None reported |

Endurance timing covers ten closed loops from WP25 to WP25; fastest-race timing starts at the first acquisition movement and ends at WP695. The times are not directly comparable. Controller logs report successful completion; absence of wall contact requires separate visual or simulator ground-truth verification. The fastest-race result is the best recorded completed result, not a theoretical optimum.

## Assessment guide

| Criterion | Points | Review material |
|---|---:|---|
| Mapping | 10 | [Method and evidence](docs/01-mapping.md) |
| Path planning | 10 | [Method and evidence](docs/02-path-planning.md) |
| Path smoothing | 10 | [Method and evidence](docs/03-path-smoothing.md) |
| Control | 10 | [Control explanation](docs/04-control.md), [source scripts](scripts/), [results](results/) |
| ROS bag | 10 | [Recording, download and replay guide](docs/05-rosbag.md) |

## Experimental Demonstration

**[Watch the project demonstration on YouTube](https://youtu.be/O_Qx3UI3dBI)**

- Test 1: 10/10 laps, PASS.
- Best endurance lap: 72.876381 seconds.
- Total endurance time: 733.324314 seconds.
- Test 2: Fastest full race, 68.39 seconds.

### Recorded data

- [Download ROS bag recordings (Google Drive)](https://drive.google.com/drive/u/2/folders/1F7oqfcxfNYQXqNkDvdumoMUDKBw46IeZ)
- [Endurance lap times](results/test1_endurance/lap_times.csv)
- [Endurance controller log](results/test1_endurance/controller.log)
- [Fastest race diagnostics](results/test2_fastest/diagnostics.txt)

## Global Path Planning

![Dijkstra path](figures/Track3_FBX_Dijkstra_Full_Preview.png)

## Path Smoothing

![Smoothed path](figures/Track3_FBX_Smoothed_Preview.png)

## System architecture

```mermaid
flowchart LR
    M[Occupancy map] --> P[Global path planning]
    P --> S[Path smoothing and velocity profile]
    S --> C[Acquisition and V848 controller]
    U[AutoDRIVE Unity] <--> B[ROS 2 bridge]
    B --> C
    C --> B
    B --> R[ROS bag]
    S --> R
    C --> R
```

The repository contains a curated final implementation rather than the entire development workspace. Original planning and smoothing scripts are included. The original FBX map-generation source and final trajectory correction have not been independently reproduced. The mapping verification code was added after the experiments. No real-vehicle safety certification or clean-machine reproduction is claimed.

## Minimal runnable source set

The final controller is kept as two separate configurations. The files below are the runtime dependencies; keep them together in the same `scripts/` directory because the Python modules import one another:

- `track3_controller_v848.py` — shared V848 controller and safety logic.
- `track3_acquisition_stage1_v848.py` — validated startup/acquisition manoeuvre.
- `track3_full_lap_v848.py` — fastest-lap path-following controller.
- `track3_full_lap_v848_10laps_stable.py` — 10-lap endurance controller.
- `track3_integrated_controller_v848.py` — Test 2 entry point.
- `track3_integrated_controller_v848_10laps_stable.py` — Test 1 entry point.
- `run_track3_v848_10laps_stable.py` — Test 1 runner and ROS bag recorder.
- `track3_race_timer_v76.py` — Test 2 timer and result logger.
- `track3_rosbag_path_publisher_v848.py` — publishes the final path for ROS bag capture.

Offline project code retained:

- `mapping/verify_planning_grid.py` — checks the archived planning-grid arrays against the occupancy map.
- `path_planning/track3_fbx_dijkstra_full.py` — full Dijkstra route planner.
- `path_smoothing/track3_fbx_smoothing.py` — PCHIP closed-loop path smoothing.
- `path_smoothing/track3_velocity_profile.py` — generates a baseline velocity profile from the supplied optimized loop.

The AutoDRIVE Unity simulator and official `autodrive_f1tenth` ROS 2 bridge are external prerequisites and must be installed separately. This repository does not include an incomplete duplicate of that bridge package.

Python library dependencies are listed in [requirements.txt](requirements.txt). ROS 2 packages such as `rclpy`, `tf2_ros`, Nav2 and the ROS message packages must come from the ROS 2 Humble installation.
