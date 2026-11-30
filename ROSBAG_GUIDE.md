# F1TENTH ROS 2 Bag Recording, Inspection, and Playback Guide

**Course:** Autonomous Vehicles  
**Student:** NEBIR NAFIZ MOLLAH (20251576)  
**Group:** Group 3  
**Track:** Sepang International Circuit  

---

## 1. Directory Structure

All rosbags and management scripts are organized directly within your workspace:
```text
/home/admin1/Documents/NEBIR/mainRepo/
├── rosbags/                      # Dedicated folder where all bag files are saved
│   └── f1tenth_run_01/           # Default or custom recorded runs
│       ├── f1tenth_run_01_0.db3  # SQLite3 message database
│       └── metadata.yaml         # Topics, types, counts, and timing metadata
└── scripts/
    ├── record_bag.sh             # Quick recording script
    ├── info_bag.sh               # Inspection & metadata verification script
    └── play_bag.sh               # Playback & replay script (with rate control)
```

---

## 2. Quick Recording Commands

### Option A: Using the Convenient Helper Script
From your repository root:
```bash
# Record to default folder 'rosbags/f1tenth_run_01'
./scripts/record_bag.sh

# Or record to a custom folder name
./scripts/record_bag.sh my_fast_run_02
```
To stop recording at any time, press **`Ctrl + C`**.

### Option B: Using Standard ROS 2 Command Directly
```bash
cd ~/Documents/NEBIR/mainRepo/rosbags
ros2 bag record -a -o f1tenth_run_01
```
- `-a`: Records all available topics (`/scan`, `/drive`, `/ego_racecar/odom`, `/opp_racecar/odom`, `/tf`, `/tf_static`, `/lap_marker`, etc.).
- `-o f1tenth_run_01`: Names the output folder.

---

## 3. Verifying and Inspecting Recorded Bags

Inspect message counts, duration, and topic types:
```bash
# Using the helper script
./scripts/info_bag.sh f1tenth_run_01

# Or using the ros2 CLI directly
ros2 bag info ~/Documents/NEBIR/mainRepo/rosbags/f1tenth_run_01
```

---

## 4. Replaying Simulation Data

### Normal Speed (1.0x):
```bash
./scripts/play_bag.sh f1tenth_run_01
```

### Half Speed (0.5x):
```bash
./scripts/play_bag.sh f1tenth_run_01 --rate 0.5
```

### 2x Fast-Forward:
```bash
./scripts/play_bag.sh f1tenth_run_01 --rate 2.0
```

> **Tip:** You can launch RViz (`rviz2 -d install/f1tenth_gym_ros/share/f1tenth_gym_ros/launch/gym_bridge.rviz`) in another terminal while running `play_bag.sh` to watch the recorded race replay visually.

---

## 5. Automatic Recording via Launch File

The simulator launch file [`gym_bridge_launch.py`](file:///home/admin1/Documents/NEBIR/mainRepo/src/f1tenth_gym_ros/launch/gym_bridge_launch.py) includes optional automated recording flags:
```bash
ros2 launch f1tenth_gym_ros gym_bridge_launch.py record_bag:=true bag_name:=f1tenth_auto_run_01
```
When launched with `record_bag:=true`, recording starts automatically when the bridge boots up and saves directly into the `rosbags/` directory.
