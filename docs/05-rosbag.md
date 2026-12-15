# 5. ROS 2 bag (10 points)

The successful endurance run recorded an SQLite3 bag for 759.442467556 s (96.0 MiB reported), containing 92,909 messages across 13 nonempty topics. The bag includes map, TF, static TF, Global Path, LiDAR, encoders, IMU, steering/throttle feedback, command copies, endurance events and ROS logs. Command-copy messages are distinct from actual actuator feedback. The event count is 13; this is a completeness check, not by itself proof of collision absence.

Review `results/test1_endurance/rosbag_info.txt` and `rosbag_topic_counts.json`. The original ROS bag database (`.db3`) and its `metadata.yaml` are available in the shared Google Drive folder linked below. Download both files and keep the metadata alongside the bag when replaying it.

After downloading the bag directory (with `metadata.yaml` and the `.db3` file together):

```bash
source /opt/ros/humble/setup.bash
export ROS_DOMAIN_ID=77
export ROS_LOCALHOST_ONLY=1
ros2 bag info <bag_directory>
# On an isolated ROS domain with no live simulator/controller:
ros2 bag play <bag_directory>
```

Do not replay the bag into the live driving ROS domain. The fastest-race test has separate log and telemetry evidence; a separate bag for it is not claimed unless supplied.

## Download

[Download ROS bag database (`.db3`) and metadata (`metadata.yaml`) from Google Drive](https://drive.google.com/drive/u/2/folders/1F7oqfcxfNYQXqNkDvdumoMUDKBw46IeZ)
