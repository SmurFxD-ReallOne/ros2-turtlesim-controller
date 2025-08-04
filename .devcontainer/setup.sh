#!/bin/bash

# ROS2 Turtlesim Development Environment Setup
# This script installs ROS2 Humble and dependencies in GitHub Codespaces

set -e

echo "🚀 Setting up ROS2 Humble in GitHub Codespaces..."

# Update system
sudo apt update

# Install ROS2 Humble
echo "📦 Installing ROS2 Humble..."
sudo apt install software-properties-common -y
sudo add-apt-repository universe -y
sudo apt update && sudo apt install curl -y
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signature=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
sudo apt update
sudo apt install ros-humble-desktop -y

# Install development tools
echo "🔧 Installing development tools..."
sudo apt install python3-colcon-common-extensions -y
sudo apt install python3-pip -y

# Install additional Python packages
pip3 install --user black flake8

# Setup ROS2 environment
echo "⚙️ Setting up ROS2 environment..."
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source /opt/ros/humble/setup.bash

# Verify installation
echo "✅ Verifying ROS2 installation..."
ros2 --version
ros2 pkg list | grep turtlesim

echo "🎉 ROS2 Humble setup complete!"
echo "📝 Next steps:"
echo "1. Build the package: colcon build"
echo "2. Source the workspace: source install/setup.bash"
echo "3. Run the demo: ros2 launch turtlesim_launch.py" 