# 5. Recording and Replaying ROS Bags

[Previous: Control](04-control.md) | [Project home](../README.md) | [Next: Runbook](06-runbook.md)

## Introduction

ROS bags store timestamped ROS 2 messages for later inspection and replay. The project records single-vehicle pose and control commands.

## Recorded Data

[ROS bag recordings — Google Drive](https://drive.google.com/drive/u/2/folders/1F7oqfcxfNYQXqNkDvdumoMUDKBw46IeZ)

Download the bag directory with its `metadata.yaml` and `.db3` file together. The shared files have not been independently inspected from this repository.

# 1. Start Recording

After preparing the ROS environment as in the [runbook](06-runbook.md), open a separate terminal before starting the controller:

```bash
ros2 bag record -o ~/autodrive_ws/track3_test1 \
  /tf \
  /autodrive/f1tenth_1/ips \
  /autodrive/f1tenth_1/imu \
  /autodrive/f1tenth_1/steering_command \
  /autodrive/f1tenth_1/throttle_command
```

These are the essential topics for the single-vehicle controller. Press Ctrl+C once the test finishes. Use a different output name for a new run.

# 2. Inspect the Recording

```bash
ros2 bag info ~/autodrive_ws/track3_test1
```

Verify message counts, duration and topics. Adjust the directory if inspecting a downloaded recording.

# 3. Replay in an Isolated ROS Domain

Do not replay commands into the active simulator domain.

```bash
source /opt/ros/humble/setup.bash
export ROS_DOMAIN_ID=77
export ROS_LOCALHOST_ONLY=1
ros2 bag play ~/autodrive_ws/track3_test1
```

# 4. Submission Evidence

Keep the bag files together. Include the [demonstration video](https://youtu.be/O_Qx3UI3dBI) and measured lap times. Pose/control recordings do not by themselves certify absence of collisions.

## Technical References

- [ROS 2 Humble — Recording and playing back data](https://docs.ros.org/en/humble/Tutorials/Beginner-CLI-Tools/Recording-And-Playing-Back-Data/Recording-And-Playing-Back-Data.html)
