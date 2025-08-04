#!/bin/bash

# ROS2 Turtlesim Controller - Quick Start Script
# This script builds and runs the turtlesim controller demo
# Compatible with macOS (M1/M2) and Linux

echo "🐢 ROS2 Turtlesim Controller - Quick Start"
echo "=========================================="

# Detect operating system
if [[ "$OSTYPE" == "darwin"* ]]; then
    echo "🍎 Detected macOS"
    ROS2_PATH="/opt/homebrew/opt/ros/humble"
    SETUP_SCRIPT="setup.zsh"
    SHELL_RC="$HOME/.zshrc"
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "🐧 Detected Linux"
    ROS2_PATH="/opt/ros/humble"
    SETUP_SCRIPT="setup.bash"
    SHELL_RC="$HOME/.bashrc"
else
    echo "❌ Unsupported operating system: $OSTYPE"
    echo "This script supports macOS and Linux only"
    exit 1
fi

# Check if ROS2 is installed
if ! command -v ros2 &> /dev/null; then
    echo "❌ ROS2 is not installed or not in PATH"
    echo ""
    if [[ "$OSTYPE" == "darwin"* ]]; then
        echo "For macOS, install ROS2 using Homebrew:"
        echo "brew install ros-humble"
        echo ""
        echo "Then source ROS2:"
        echo "source $ROS2_PATH/$SETUP_SCRIPT"
    else
        echo "For Linux, install ROS2 using apt:"
        echo "sudo apt install ros-humble-desktop"
        echo ""
        echo "Then source ROS2:"
        echo "source $ROS2_PATH/$SETUP_SCRIPT"
    fi
    exit 1
fi

echo "✅ ROS2 found: $(ros2 --version | head -n1)"

# Source ROS2 if not already sourced
if [[ -z "$ROS_DISTRO" ]]; then
    echo "📦 Sourcing ROS2 environment..."
    source "$ROS2_PATH/$SETUP_SCRIPT"
fi

# Check if turtlesim is available
if ! ros2 pkg list | grep -q turtlesim; then
    echo "❌ Turtlesim package not found"
    if [[ "$OSTYPE" == "darwin"* ]]; then
        echo "Installing turtlesim..."
        brew install ros-humble-turtlesim
    else
        echo "Installing turtlesim..."
        sudo apt update
        sudo apt install ros-humble-turtlesim
    fi
fi

echo "✅ Turtlesim package found"

# Check if colcon is available
if ! command -v colcon &> /dev/null; then
    echo "❌ colcon not found"
    if [[ "$OSTYPE" == "darwin"* ]]; then
        echo "Installing colcon..."
        brew install python3-colcon-common-extensions
    else
        echo "Installing colcon..."
        sudo apt install python3-colcon-common-extensions
    fi
fi

# Build the package
echo "🔨 Building turtlesim_controller package..."
if colcon build; then
    echo "✅ Build successful"
else
    echo "❌ Build failed"
    exit 1
fi

# Source the workspace
echo "📦 Sourcing workspace..."
if [[ "$OSTYPE" == "darwin"* ]]; then
    source install/setup.zsh
else
    source install/setup.bash
fi

# Check if package was built correctly
if ros2 pkg list | grep -q turtlesim_controller; then
    echo "✅ turtlesim_controller package found"
else
    echo "❌ turtlesim_controller package not found"
    exit 1
fi

echo ""
echo "🚀 Starting Turtlesim Demo..."
echo "=============================="
echo ""
echo "This will start:"
echo "1. Turtlesim simulation"
echo "2. Turtle controller (automatic movement)"
echo "3. Turtle subscriber (pose monitoring)"
echo "4. Turtle teleop (manual control with arrow keys)"
echo ""
echo "Controls:"
echo "- Arrow keys: Manual turtle control"
echo "- Ctrl+C: Stop all nodes"
echo ""
echo "Press any key to continue..."
read -n 1 -s

# Run the launch file
ros2 launch turtlesim_launch.py 