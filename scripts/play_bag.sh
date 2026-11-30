#!/usr/bin/env bash
# ==============================================================================
# F1TENTH ROS 2 Bag Playback Script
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

BAG_TARGET="f1tenth_run_01"
RATE="1.0"
EXTRA_ARGS=()

# Parse arguments: pass bag name or options like --rate 0.5
while [[ $# -gt 0 ]]; do
    case "$1" in
        --rate|-r)
            RATE="$2"
            shift 2
            ;;
        -*)
            EXTRA_ARGS+=("$1")
            shift
            ;;
        *)
            BAG_TARGET="$1"
            shift
            ;;
    esac
done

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
echo -e "\033[1;32m▶️    F1TENTH ROSBAG PLAYER\033[0m"
echo -e "\033[1;37m    Playing: $BAG_PATH\033[0m"
echo -e "\033[1;37m    Rate   : ${RATE}x\033[0m"
echo -e "\033[1;33m    Tip: Open RViz2 in another terminal to watch the replay!\033[0m"
echo -e "\033[1;36m==============================================================\033[0m\n"

ros2 bag play "$BAG_PATH" --rate "$RATE" "${EXTRA_ARGS[@]}"
