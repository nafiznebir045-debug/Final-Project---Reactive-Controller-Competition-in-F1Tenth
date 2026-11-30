# 🏎️ F1TENTH Autonomous Racing: Follow-the-Gap Reactive Controller

![ROS 2](https://img.shields.io/badge/ROS_2-Jazzy%20%7C%20Humble-3498DB?style=for-the-badge&logo=ros)
![Language](https://img.shields.io/badge/Language-Python%203-F39C12?style=for-the-badge&logo=python)
![Track](https://img.shields.io/badge/Track-Sepang%20International%20Circuit-E74C3C?style=for-the-badge)
![Group](https://img.shields.io/badge/Group-3-2ECC71?style=for-the-badge)
![Status](https://img.shields.io/badge/Challenge%201%20%26%202-Completed%20(100%25)-green?style=for-the-badge)

---

## 📋 Student & Course Metadata

| Field | Detail |
|-------|--------|
| **Student Name** | NEBIR NAFIZ MOLLAH |
| **Student ID** | 20251576 |
| **Course** | Vehicle Sensors |
| **Group** | Group 3 |
| **Assigned Track** | Sepang International Circuit |
| **Algorithm** | Follow-the-Gap + Disparity Extender |

---

## 🎥 Simulation & Telemetry Demo Video

▶️ **Watch the full demo on YouTube:** [https://youtu.be/2VK8ZXRtPoI](https://youtu.be/2VK8ZXRtPoI)

---

## 🏁 Competition Requirements

> **Challenge 1 — Static Obstacle Challenge** | **Challenge 2 — Dynamic Obstacle Challenge (Robot Overtaking)**

### ⏱️ Challenge 1: Static Obstacle Challenge

Add **5 obstacles** to the assigned track. The robot must complete **10 consecutive laps** without colliding with any obstacle.

### ⏱️ Challenge 2: Dynamic Obstacle Challenge (Robot Overtaking)

Add **3 additional robots** to the track. The robots must be positioned consecutively with a **5-meter distance** between each robot.
- The original robot must start **at the rear** of the formation, behind all three additional robots.
- The original robot must **overtake** the new robots during the race, treating them as dynamic obstacles.
- Both robots must operate using algorithms developed during the first part of the project.
- Both robots must complete **10 consecutive laps without colliding** on the assigned track.

---

## 🏆 Performance & Competition Results

The controller was benchmarked over **10 full consecutive laps** on the official **Sepang International Circuit** map with **zero collisions** across all laps.

| Lap Number | Lap Time (s) | Average Speed (m/s) | Track Distance (m) | Status |
|:---:|:---:|:---:|:---:|:---:|
| **Lap 1** | 61.3 s | 7.68 m/s | 470.9 m | Clean (0 Collisions) |
| **Lap 2** | 58.3 s | 8.08 m/s | 470.9 m | Clean (0 Collisions) |
| **Lap 3** | 58.5 s | 8.05 m/s | 470.9 m | Clean (0 Collisions) |
| **Lap 4** | 58.2 s | 8.09 m/s | 471.0 m | Clean (0 Collisions) |
| **Lap 5** | 58.3 s | 8.08 m/s | 470.9 m | Clean (0 Collisions) |
| **Lap 6** | 58.0 s | 8.12 m/s | 470.9 m | Clean (0 Collisions) |
| **Lap 7** | 58.1 s | 8.11 m/s | 470.8 m | Clean (0 Collisions) |
| **Lap 8** | 59.1 s | 7.97 m/s | 470.9 m | Clean (0 Collisions) |
| **Lap 9** | 58.2 s | 8.09 m/s | 470.9 m | Clean (0 Collisions) |
| **Lap 10** | **58.0 s** | **8.12 m/s** | 470.9 m | ⭐ **FASTEST LAP** |

- **Total Completed Laps:** 10 / 10 Consecutive Laps
- **Wall Collisions:** 0 (100% Collision-Free Navigation)
- **⚡ Fastest Lap Time:** **58.0 seconds**
- **⏱️ Average Lap Time:** **58.6 seconds**

---

## 🧠 Algorithmic Approach: High-Performance Follow-the-Gap

The vehicle navigates reactively using an advanced, multi-stage **Follow-the-Gap (FTG)** architecture with disparity extension, obstacle inflation, and curvature-adaptive speed profiling.

```
       [Raw 2D LiDAR Scan (/scan)]
                   │
                   ▼
     [1. Preprocessing & Moving Avg]
                   │
                   ▼
    [2. Disparity Extender Algorithm]
                   │
                   ▼
   [3. Dynamic Safety Bubble Inflation]
                   │
                   ▼
     [4. Widest Free-Space Gap Search]
                   │
                   ▼
     [5. Hybrid Target Point Selection]
     (68% Deepest Range + 32% Center)
                   │
                   ▼
    [6. Curvature-Adaptive Speed Profiler]
     (Steering & Slew-Rate Limiting)
                   │
                   ▼
    [AckermannDriveStamped (/drive)]
```

### Key Parameters

| Parameter | Value | Description |
|-----------|-------|-------------|
| Bubble Radius | 0.46 m | Safety inflation radius |
| Disparity Threshold | 0.3 m | Edge detection jump |
| Width Margin | 0.42 m | Car half-width for extension |
| Max Speed | 8.0 m/s | Straightaway speed cap |
| Min Speed | 2.5 m/s | Corner minimum speed |

---

## 🛰️ Digital Telemetry System

The simulation includes a full **live telemetry stack**:

| Component | Description |
|-----------|-------------|
| **RViz Overlay** | Lap-by-lap results shown directly in the simulator view (`lap :X => XX.X sec \| collision=0`) |
| **Tkinter HUD** | Floating window showing driver name, lap progress, timer, speed & steer gauges, lap split history |
| **Web Dashboard** | Browser cockpit at `http://localhost:8088` — full telemetry JSON feed |

---

## 📦 ROS 2 Bag Recording

Recorded data is stored in `rosbags/Ros_2_Bag/` using the ROS 2 bag format.

### Topics Recorded (24 total)

| Topic | Type |
|-------|------|
| `/scan` | `sensor_msgs/msg/LaserScan` |
| `/drive` | `ackermann_msgs/msg/AckermannDriveStamped` |
| `/ego_racecar/odom` | `nav_msgs/msg/Odometry` |
| `/opp_racecar/odom` | `nav_msgs/msg/Odometry` |
| `/opp_racecar2/odom` | `nav_msgs/msg/Odometry` |
| `/opp_racecar3/odom` | `nav_msgs/msg/Odometry` |
| `/map` | `nav_msgs/msg/OccupancyGrid` |
| `/tf`, `/tf_static` | `tf2_msgs/msg/TFMessage` |
| `/lap_info`, `/lap_marker` | `std_msgs/msg/String`, `visualization_msgs/msg/Marker` |

### Quick Commands

```bash
# Record all topics
./scripts/record_bag.sh

# Inspect bag info
./scripts/info_bag.sh Ros_2_Bag

# Playback at normal speed
./scripts/play_bag.sh Ros_2_Bag

# Playback at half speed
./scripts/play_bag.sh Ros_2_Bag --rate 0.5

# Export to CSV
python3 scripts/export_bag_to_csv.py
```

### CSV Export

Bag data is exported to `rosbags/csv_export/`:

| File | Contents |
|------|----------|
| `scan.csv` | LiDAR range data (timestamp, angle bounds, 36-beam sample) |
| `ego_racecar_odom.csv` | Ego vehicle position, velocity (x, y, z, vel_x, vel_y, ang_z) |

---

## 🗂️ Project Structure

```
mainRepo/
├── README.md                          # This file
├── ROSBAG_GUIDE.md                    # Full ROS bag usage guide
├── runsim                             # One-command launch script
├── telemetry_hud.py                   # Tkinter floating HUD
├── telemetry_dashboard.html           # Browser cockpit (port 8088)
├── scripts/
│   ├── record_bag.sh                  # Record all ROS topics
│   ├── info_bag.sh                    # Inspect bag metadata
│   ├── play_bag.sh                    # Replay bag data
│   └── export_bag_to_csv.py          # Export bag to CSV format
├── rosbags/
│   ├── Ros_2_Bag/                     # Recorded ROS 2 bag
│   │   ├── metadata.yaml
│   │   └── Ros_2_Bag_0.db3
│   └── csv_export/                    # Exported CSV data
│       ├── scan.csv
│       └── ego_racecar_odom.csv
└── src/
    ├── controllers/
    │   └── controllers/
    │       └── gap_node.py            # Follow-the-Gap controller
    └── f1tenth_gym_ros/
        ├── config/
        │   └── sim.yaml               # 4 agents, Sepang, 1x speed
        └── launch/
            ├── gym_bridge_launch.py   # Main launch file
            └── gym_bridge.rviz        # RViz configuration
```

---

## 🚀 Quick Start

```bash
# From the project root:
./runsim
```

This will:
1. Source ROS 2 and local packages
2. Launch the F1TENTH simulator with 4 cars on Sepang
3. Start the Follow-the-Gap controller with live telemetry
4. Open RViz2 with the top-down Sepang view
5. Launch the floating Tkinter HUD

---

## 🗣️ Oral Project Defense Preparation

| Question | Key Answer |
|----------|-----------|
| Why Disparity Extender? | Prevents corner clipping by inflating edges by car half-width (0.42 m) |
| How does the Safety Bubble work? | Zeros out rays within angular span of closest obstacle at radius 0.46 m |
| How is target point selected? | 68% deepest range + 32% gap center — balances speed vs clearance |
| How are laps detected reliably? | Odometry projected onto start-line vector; 350 m cooldown prevents false triggers |

---

*Track: Sepang International Circuit | Algorithm: Follow-the-Gap + Disparity Extender | Autonomous Vehicles Project*
*NEBIR NAFIZ MOLLAH (20251576) — Group 3 — Vehicle Sensors*
