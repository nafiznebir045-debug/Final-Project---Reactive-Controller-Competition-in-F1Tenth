#!/usr/bin/env bash
# ==============================================================================
# F1TENTH ROS 2 Bag Recording Script
# Student: NEBIR NAFIZ MOLLAH (20251576) | Group 3
# ==============================================================================

set -e

# Setup ROS 2 environment
if [ -f "/opt/ros/humble/setup.bash" ]; then
    source /opt/ros/humble/setup.bash
elif [ -f "/opt/ros/jazzy/setup.bash" ]; then
    source /opt/ros/jazzy/setup.bash
fi

export ROS_LOCALHOST_ONLY=1
export ROS_DOMAIN_ID=42

SCRIPT_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." >/dev/null 2>&1 && pwd)"
ROSBAG_DIR="$SCRIPT_DIR/rosbags"
mkdir -p "$ROSBAG_DIR"

BAG_NAME="${1:-f1tenth_run_01}"
OUTPUT_PATH="$ROSBAG_DIR/$BAG_NAME"

if [ -d "$OUTPUT_PATH" ]; then
    TIMESTAMP=$(date +%Y%m%d_%H%M%S)
    echo -e "\033[1;33m[!] Folder '$OUTPUT_PATH' already exists. Renaming to '${BAG_NAME}_${TIMESTAMP}'...\033[0m"
    BAG_NAME="${BAG_NAME}_${TIMESTAMP}"
    OUTPUT_PATH="$ROSBAG_DIR/$BAG_NAME"
fi

echo -e "\033[1;36m==============================================================\033[0m"
echo -e "\033[1;32m📹   F1TENTH ROSBAG RECORDER\033[0m"
echo -e "\033[1;37m    Driver : NEBIR NAFIZ MOLLAH (20251576) | Group 3\033[0m"
echo -e "\033[1;37m    Output : $OUTPUT_PATH\033[0m"
echo -e "\033[1;37m    Topics : All topics (-a)\033[0m"
echo -e "\033[1;33m    Press [Ctrl + C] anytime to stop recording.\033[0m"
echo -e "\033[1;36m==============================================================\033[0m\n"

cd "$ROSBAG_DIR"
ros2 bag record -a -o "$BAG_NAME"
