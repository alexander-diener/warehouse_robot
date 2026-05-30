# ROS2 Warehouse Robot Controller

A small ROS2 project demonstrating basic autonomous navigation behavior for a simulated warehouse robot.

The robot subscribes to LaserScan data, detects obstacles in front of it, and publishes velocity commands to avoid collisions.

## Demo

![Gazebo warehouse robot simulation](docs/images/gazebo_simulation.png)

## Project Goal

This project is a learning and portfolio project for autonomous mobile robotics and industrial automation.

It demonstrates how a ROS2 node can control a mobile robot in simulation using LiDAR data and velocity commands. The long-term goal is to extend this into a simple autonomous warehouse robot with obstacle avoidance, warehouse navigation, and task execution.

## Features

- ROS2 Jazzy package
- TurtleBot3 Gazebo simulation
- LaserScan-based obstacle detection
- Velocity command publishing via `/cmd_vel`
- Reactive obstacle avoidance
- Simple autonomous driving behavior
- Suitable as a robotics learning project for industrial automation and autonomous mobile robots

## Technologies

- ROS2 Jazzy
- Python
- Gazebo
- TurtleBot3
- `sensor_msgs/LaserScan`
- `geometry_msgs/TwistStamped`
- Linux / WSL2

## How It Works

The controller node subscribes to the `/scan` topic and reads LiDAR distance measurements.

The robot checks the distance in front of it:

- If the path is clear, it drives forward.
- If an obstacle is detected closer than `0.6 m`, it stops moving forward and turns.

The node publishes velocity commands to `/cmd_vel`.

## Current ROS2 Nodes

Example output:

```bash
ros2 node list
```

```text
/robot_controller
/robot_state_publisher
/ros_gz_bridge
```

## Current ROS2 Topics

Example output:

```bash
ros2 topic list
```

```text
/clock
/cmd_vel
/imu
/joint_states
/odom
/parameter_events
/robot_description
/rosout
/scan
/tf
/tf_static
```

## Run the Simulation

Start Gazebo with TurtleBot3:

```bash
source /opt/ros/jazzy/setup.bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo empty_world.launch.py
```

## Build the Package

Open a new terminal:

```bash
cd ~/robot_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select warehouse_robot
source install/setup.bash
```

## Run the Controller

```bash
ros2 run warehouse_robot robot_controller
```

## Check the Active Nodes

```bash
ros2 node list
```

Expected output:

```text
/robot_controller
/robot_state_publisher
/ros_gz_bridge
```

## Check Velocity Commands

```bash
ros2 topic echo /cmd_vel
```

Example output:

```yaml
header:
  stamp:
    sec: 0
    nanosec: 0
  frame_id: ''
twist:
  linear:
    x: 0.2
    y: 0.0
    z: 0.0
  angular:
    x: 0.0
    y: 0.0
    z: 0.0
```

## Repository Structure

```text
warehouse_robot/
├── README.md
├── package.xml
├── setup.py
├── setup.cfg
├── resource/
│   └── warehouse_robot
└── warehouse_robot/
    ├── __init__.py
    └── robot_controller.py
```

## Roadmap

Planned improvements:

- Add a custom warehouse world
- Add shelves and obstacle zones
- Add a launch file for the complete system
- Add screenshots and demo video
- Add ROS2 Nav2 integration
- Add goal-based navigation
- Add a simple pickup/drop-off task planner
- Add a C#/.NET dashboard for robot monitoring

## Portfolio Description

Developed a ROS2-based autonomous robot controller in Python for a simulated warehouse robot. Implemented LaserScan-based obstacle detection and velocity control via `/cmd_vel` in Gazebo/TurtleBot3 simulation.

## Status

Current version: basic reactive obstacle avoidance in simulation.
