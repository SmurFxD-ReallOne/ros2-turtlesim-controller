# ROS2 Turtlesim Manipulation Task

## Task Description
This project demonstrates how to manipulate the turtlesim package in ROS2 (Robot Operating System 2). The goal is to control a simulated turtle robot and perform various operations.

## Quick Start with GitHub Codespaces (Recommended)

### 1. Open in Codespaces
1. Go to your GitHub repository
2. Click the green "Code" button
3. Select "Codespaces" tab
4. Click "Create codespace on main"

### 2. Wait for Setup
The devcontainer will automatically:
- Install Ubuntu 22.04
- Install ROS2 Humble
- Install development tools
- Configure the environment

### 3. Run the Project
```bash
# Make script executable
chmod +x quick_start.sh

# Run the demo
./quick_start.sh
```

## Project Structure
```
turtl/
├── README.md
├── CODESPACES.md               # Detailed Codespaces guide
├── quick_start.sh              # Quick start script
├── .devcontainer/              # Codespaces configuration
│   └── setup.sh
├── src/
│   └── turtlesim_controller/
│       ├── package.xml
│       ├── setup.py
│       ├── setup.cfg
│       └── turtlesim_controller/
│           ├── __init__.py
│           ├── turtle_controller.py
│           ├── turtle_subscriber.py
│           └── turtle_publisher.py
└── launch/
    └── turtlesim_launch.py
```

## Features Implemented

### 1. Turtle Controller (`turtle_controller.py`)
- Moves turtle in a square pattern
- Changes turtle color randomly
- Demonstrates velocity control

### 2. Turtle Subscriber (`turtle_subscriber.py`)
- Subscribes to turtle pose
- Prints position and orientation
- Monitors turtle movement

### 3. Turtle Publisher (`turtle_publisher.py`)
- Publishes velocity commands
- Creates circular motion
- Demonstrates topic publishing

## ROS2 Topics Used
- `/turtle1/cmd_vel` - Velocity commands
- `/turtle1/pose` - Turtle position and orientation
- `/turtle1/color_sensor` - Color sensor data
- `/turtle1/set_pen` - Pen settings

## ROS2 Services Used
- `/turtle1/set_pen` - Set pen color and width
- `/turtle1/teleport_absolute` - Teleport turtle to position
- `/turtle1/teleport_relative` - Move turtle relative to current position

## Learning Objectives
1. Understanding ROS2 node communication
2. Publishing and subscribing to topics
3. Using ROS2 services
4. Velocity control of robots
5. Coordinate systems in robotics
6. Basic robot programming concepts

## Testing in Codespaces

### Advantages
✅ **No Local Installation Required**  
✅ **Consistent Environment**  
✅ **Easy to Share**  
✅ **Version Control Integration**  
✅ **Multiple Users Can Test**  

### Limitations
❌ **GUI Performance**: Turtlesim GUI may be slow  
❌ **Network Dependency**: Requires internet connection  
❌ **Resource Limits**: Free tier has usage limits  

### What You Can Test
- ✅ ROS2 node communication
- ✅ Topic publishing/subscribing
- ✅ Service calls
- ✅ Package building
- ✅ Node functionality
- ⚠️ GUI applications (limited)

## Manual Setup (Alternative)
```bash
# Build the package
colcon build

# Source the workspace
source install/setup.bash

# Run the demo
ros2 launch turtlesim_launch.py
```

## Troubleshooting

### Codespaces Issues:
- **Issue**: "Command not found: ros2"
  - **Solution**: Wait for setup to complete, then `source /opt/ros/humble/setup.bash`
- **Issue**: "Permission denied"
  - **Solution**: `chmod +x quick_start.sh`
- **Issue**: "GUI not displaying"
  - **Solution**: This is normal in Codespaces. Focus on testing ROS2 functionality

## Next Steps
- Modify the controller to create different patterns
- Add obstacle avoidance
- Implement multiple turtle control
- Create custom messages and services
- Add visualization tools

## Contributing
Feel free to modify and extend this project. Add your own turtle control algorithms and share your improvements!

For detailed Codespaces instructions, see [CODESPACES.md](CODESPACES.md). 