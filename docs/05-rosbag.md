# 5. ROS 2 Bag

The recorded ROS bag files are stored in the shared Google Drive folder:

[Download ROS bag recordings](https://drive.google.com/drive/u/2/folders/1F7oqfcxfNYQXqNkDvdumoMUDKBw46IeZ)

Download the bag directory with both files kept together:

- `metadata.yaml`
- `*.db3`

Inspect and replay the bag on an isolated ROS domain, not in the live simulator/controller domain:

```bash
source /opt/ros/humble/setup.bash
export ROS_DOMAIN_ID=77
export ROS_LOCALHOST_ONLY=1
ros2 bag info <bag_directory>
ros2 bag play <bag_directory>
```

To create a new minimal recording for the single vehicle, start this in a separate terminal before the controller:

```bash
ros2 bag record -o track3_test1 \
  /tf /tf_static \
  /autodrive/f1tenth_1/ips \
  /autodrive/f1tenth_1/imu \
  /autodrive/f1tenth_1/lidar \
  /autodrive/f1tenth_1/steering_command \
  /autodrive/f1tenth_1/throttle_command
```

Stop recording with Ctrl+C after the test finishes. The simulator bridge must already be publishing the listed topics.
