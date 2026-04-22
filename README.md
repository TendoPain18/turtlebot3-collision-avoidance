# TurtleBot3 Collision Avoidance 🚧🤖

A ROS Python node that drives a TurtleBot3 autonomously in Gazebo while avoiding obstacles using LiDAR data, tracking visited positions with odometry, and publishing real-time RViz markers — ensuring the robot never visits the same area twice.

<div align="center">
  <img src="images/thumbnail.png" alt="Project Thumbnail" width="700"/>
</div>

<br>
<div align="center">
  <a href="https://codeload.github.com/TendoPain18/turtlebot3-collision-avoidance/legacy.zip/main">
    <img src="https://img.shields.io/badge/Download-Files-brightgreen?style=for-the-badge&logo=download&logoColor=white" alt="Download Files" style="height: 50px;"/>
  </a>
</div>

## 📋 Description

This mini project implements an autonomous collision avoidance node for a simulated TurtleBot3 in ROS Noetic. The robot drives forward, detects obstacles using the front-facing LiDAR scan, and turns randomly to avoid them. A key feature is **position tracking via odometry** — the robot logs every visited position and avoids revisiting the same area after a configurable cooldown period, encouraging broader environment exploration.

Visited positions are visualized in real-time as red markers in RViz.

## 🎥 Demo Video

The `mini_project_2.mp4` video covers the full workflow — workspace setup, creating the ROS package, writing the node, running the simulation, and observing the robot navigating autonomously.

## ✨ Features

- **Obstacle Detection**: Uses `/scan` (LiDAR) to detect objects within 30 cm in a 60° front-facing cone
- **Random Avoidance Turns**: When an obstacle is detected, the robot stops and turns randomly to find a clear path
- **Position Tracking**: Subscribes to `/odom` to record visited positions every 0.5 m
- **No-Revisit Logic**: If the robot returns to a previously visited area after a 5-second cooldown, it turns to explore a new direction
- **RViz Markers**: Publishes red point markers on `/visualization_marker` to visualize all visited positions

## ⚙️ Tunable Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `AVOID_DISTANCE` | 0.3 m | Obstacle detection threshold |
| `FRONT_ANGLE_DEGREES` | 30° | Half-angle of front detection cone |
| `LINEAR_SPEED` | 0.2 m/s | Forward driving speed |
| `TURN_SPEED` | 5 rad/s | Maximum random turn speed |
| `SAVE_DISTANCE` | 0.5 m | Distance travelled before saving a new position |
| `POSITION_THRESHOLD` | 0.1 m | Radius to consider a position as "visited" |
| `COOLDOWN_SECONDS` | 5.0 s | Time before triggering a revisit turn |

## 📡 ROS Interface

| Topic | Type | Role |
|-------|------|------|
| `/scan` | `sensor_msgs/LaserScan` | LiDAR input for obstacle detection |
| `/odom` | `nav_msgs/Odometry` | Position tracking |
| `/cmd_vel` | `geometry_msgs/Twist` | Velocity commands to the robot |
| `/visualization_marker` | `visualization_msgs/Marker` | Visited position markers in RViz |

## 🚀 Quick Start

```bash
# 1. Set TurtleBot3 model
export TURTLEBOT3_MODEL=burger

# 2. Launch Gazebo simulation
roslaunch turtlebot3_gazebo turtlebot3_world.launch

# 3. Run the collision avoidance node (new terminal)
rosrun collision_avoidance collision_avoidance.py
```

## 📁 Repository Structure

```
turtlebot3-collision-avoidance/
├── mini_project_2/
│   └── catkin_ws/
│       └── src/
│           └── collision_avoidance/     # ROS package
│               ├── scripts/
│               │   └── collision_avoidance.py
│               ├── CMakeLists.txt
│               └── package.xml
└── mini_project_2.mp4                   # Tutorial demo video
```

## 🛠️ Requirements

- Ubuntu 20.04
- ROS Noetic
- TurtleBot3 simulation packages: `ros-noetic-turtlebot3-simulations`

## 🙏 Acknowledgments

- ROBOTIS TurtleBot3 simulation packages

<br>
<div align="center">
  <a href="https://codeload.github.com/TendoPain18/turtlebot3-collision-avoidance/legacy.zip/main">
    <img src="https://img.shields.io/badge/Download-Files-brightgreen?style=for-the-badge&logo=download&logoColor=white" alt="Download Files" style="height: 50px;"/>
  </a>
</div>

## <!-- CONTACT -->
<div id="toc" align="center">
  <ul style="list-style: none">
    <summary>
      <h2 align="center">
        🚀
        CONTACT ME
        🚀
      </h2>
    </summary>
  </ul>
</div>
<table align="center" style="width: 100%; max-width: 600px;">
<tr>
  <td style="width: 20%; text-align: center;">
    <a href="https://www.linkedin.com/in/amr-ashraf-86457134a/" target="_blank">
      <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" style="height: 33px; width: 120px;"/>
    </a>
  </td>
  <td style="width: 20%; text-align: center;">
    <a href="https://github.com/TendoPain18" target="_blank">
      <img src="https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white" style="height: 33px; width: 120px;"/>
    </a>
  </td>
  <td style="width: 20%; text-align: center;">
    <a href="mailto:amrgadalla01@gmail.com">
      <img src="https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white" style="height: 33px; width: 120px;"/>
    </a>
  </td>
  <td style="width: 20%; text-align: center;">
    <a href="https://www.facebook.com/amr.ashraf.7311/" target="_blank">
      <img src="https://img.shields.io/badge/Facebook-1877F2?style=for-the-badge&logo=facebook&logoColor=white" style="height: 33px; width: 120px;"/>
    </a>
  </td>
  <td style="width: 20%; text-align: center;">
    <a href="https://wa.me/201019702121" target="_blank">
      <img src="https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" style="height: 33px; width: 120px;"/>
    </a>
  </td>
</tr>
</table>
<!-- END CONTACT -->

## **Navigate smart, explore everywhere, hit nothing! 🚧✨**
