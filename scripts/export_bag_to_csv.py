#!/usr/bin/env python3
"""
Export ROS 2 Bag to CSV
NEBIR NAFIZ MOLLAH (20251576) - Group 3
Course: Vehicle Sensors
"""

import csv
import os
import sys
from pathlib import Path

try:
    from rosbags.rosbag2 import Reader
    from rosbags.typesys import Stores, get_typestore
except ImportError:
    print("ERROR: rosbags not installed. Run: pip3 install rosbags")
    sys.exit(1)

BAG_DIR = Path(__file__).parent.parent / "rosbags" / "Ros_2_Bag"
CSV_DIR = Path(__file__).parent.parent / "rosbags" / "csv_export"

def stamp_to_sec(sec, nanosec):
    return sec + nanosec * 1e-9

def export_bag(bag_path: Path, out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    typestore = get_typestore(Stores.ROS2_HUMBLE)

    writers = {}

    with Reader(bag_path) as reader:
        connections_info = [(c.topic, c.msgtype) for c in reader.connections]
        print(f"\n📦 Bag: {bag_path.name}")
        print(f"   Topics found: {len(connections_info)}")
        for topic, msgtype in connections_info:
            print(f"   - {topic}  [{msgtype}]")

        for connection, timestamp, rawdata in reader.messages():
            topic = connection.topic
            msgtype = connection.msgtype
            safe_name = topic.replace("/", "_").strip("_")

            try:
                msg = typestore.deserialize_cdr(rawdata, msgtype)
            except Exception:
                continue

            # ---- /odom ----
            if topic in ("/odom", "/ego_racecar/odom") and "nav_msgs" in msgtype:
                row = {
                    "timestamp_ns": timestamp,
                    "time_s": timestamp * 1e-9,
                    "pos_x": msg.pose.pose.position.x,
                    "pos_y": msg.pose.pose.position.y,
                    "pos_z": msg.pose.pose.position.z,
                    "vel_x": msg.twist.twist.linear.x,
                    "vel_y": msg.twist.twist.linear.y,
                    "ang_z": msg.twist.twist.angular.z,
                }

            # ---- /scan ----
            elif topic in ("/scan", "/ego_racecar/scan") and "LaserScan" in msgtype:
                ranges_str = ";".join(f"{r:.4f}" for r in list(msg.ranges)[:36])  # first 36 beams
                row = {
                    "timestamp_ns": timestamp,
                    "time_s": timestamp * 1e-9,
                    "angle_min": msg.angle_min,
                    "angle_max": msg.angle_max,
                    "range_min": msg.range_min,
                    "range_max": msg.range_max,
                    "ranges_sample_36": ranges_str,
                }

            # ---- /drive ----
            elif "drive" in topic.lower() and "AckermannDrive" in msgtype:
                drive = msg.drive if hasattr(msg, "drive") else msg
                row = {
                    "timestamp_ns": timestamp,
                    "time_s": timestamp * 1e-9,
                    "speed": drive.speed,
                    "steering_angle": drive.steering_angle,
                }

            else:
                continue  # skip other topics for CSV

            if safe_name not in writers:
                csv_path = out_dir / f"{safe_name}.csv"
                f = open(csv_path, "w", newline="")
                w = csv.DictWriter(f, fieldnames=list(row.keys()))
                w.writeheader()
                writers[safe_name] = (f, w)

            writers[safe_name][1].writerow(row)

    for name, (f, _) in writers.items():
        f.close()
        print(f"   ✅ Exported: csv_export/{name}.csv")

    print(f"\n📁 CSV files saved to: {out_dir}")


if __name__ == "__main__":
    if not BAG_DIR.exists():
        print(f"ERROR: Bag not found at {BAG_DIR}")
        print("Usage: python3 export_bag_to_csv.py")
        sys.exit(1)

    export_bag(BAG_DIR, CSV_DIR)
    print("\nDone! ✅")
