#!/usr/bin/env bash
# ==============================================================================
# F1TENTH ROS 2 Bag Inspection Script
# Student: NEBIR NAFIZ MOLLAH (20251576) | Group 3
# ==============================================================================

set -e

if [ -f "/opt/ros/humble/setup.bash" ]; then
    source /opt/ros/humble/setup.bash
elif [ -f "/opt/ros/jazzy/setup.bash" ]; then
    source /opt/ros/jazzy/setup.bash
fi

export ROS_LOCALHOST_ONLY=1
export ROS_DOMAIN_ID=42

SCRIPT_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." >/dev/null 2>&1 && pwd)"
ROSBAG_DIR="$SCRIPT_DIR/rosbags"

BAG_TARGET="${1:-f1tenth_run_01}"

# Resolve bag path if given just the folder name or full path
if [ -d "$ROSBAG_DIR/$BAG_TARGET" ]; then
    BAG_PATH="$ROSBAG_DIR/$BAG_TARGET"
elif [ -d "$BAG_TARGET" ]; then
    BAG_PATH="$BAG_TARGET"
else
    echo -e "\033[1;31mError: Rosbag folder '$BAG_TARGET' not found in '$ROSBAG_DIR'!\033[0m"
    echo -e "\033[1;33mAvailable rosbags:\033[0m"
    ls -l "$ROSBAG_DIR" 2>/dev/null || echo "No bags recorded yet."
    exit 1
fi

echo -e "\033[1;36m==============================================================\033[0m"
echo -e "\033[1;32m🔍   F1TENTH ROSBAG INFO INSPECTOR\033[0m"
echo -e "\033[1;37m    Inspecting: $BAG_PATH\033[0m"
echo -e "\033[1;36m==============================================================\033[0m\n"

ros2 bag info "$BAG_PATH"
