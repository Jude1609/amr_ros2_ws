# AMR — Autonomous Mobile Robot (ROS 2)

An autonomous mobile robot built on **ROS 2 Humble** and **Raspberry Pi 4B** with camera-based vision, differential drive, **Nav2 + SLAM** navigation, **precise docking**, and a **web HMI** for live control and monitoring.

![ROS 2](https://img.shields.io/badge/ROS_2-Humble-22314E?style=flat-square&logo=ros&logoColor=white)
![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-4B-A22846?style=flat-square&logo=raspberrypi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=flat-square&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Vision-5C3EE8?style=flat-square&logo=opencv&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

## Demo

**AMR platform — solar-plant inspection application**

| Autonomous drive | Navigation / inspection |
|---|---|
| ![AMR demo](docs/amr_a.gif) | ![AMR navigation](docs/amr_b.gif) |

## Highlights
- Differential-drive control with motor driver + encoder odometry
- SLAM and **Nav2** path planning / localization
- **Precise docking** and trolley-movement behaviour for industrial use
- Camera node with OpenCV object tracking
- **FastAPI + WebSocket HMI**: live camera feed, goal assignment, status dashboard
- Modular ROS 2 packages (`bringup`, `driver`, `vision`, `http_api`, `navigation`)

## Architecture

![AMR architecture](docs/architecture.png)

```
Camera / Motor Driver / LiDAR
            │
            ▼
   Raspberry Pi 4B (ROS 2 Humble)
   ├── camera_node      (OpenCV)
   ├── drive_node       (diff drive + odom)
   ├── nav2_controller  (SLAM + Nav)
   └── http_api_node    (FastAPI/WebSocket)
            │
            ▼
   Web HMI (browser/mobile)
```

## Packages
| Package | Description |
|---|---|
| `amr_bringup` | Launch files, configs, startup |
| `amr_driver` | Motor driver node, hardware interface |
| `amr_vision` | Camera node, tracking, visual servoing |
| `amr_http_api` | REST API, WebSocket, chat interface |
| `amr_navigation` | Nav2 config, SLAM, path planning |

## Quick Start
```bash
source /opt/ros/humble/setup.bash
cd ~/amr_ros2_ws
colcon build --symlink-install
ros2 launch amr_bringup amr_bringup.launch.py
```

## Hardware
- Raspberry Pi 4B (4GB+)
- USB/CSI camera
- Differential-drive motor controller + encoders
- Optional LiDAR for SLAM

## API
| Endpoint | Method | Description |
|---|---|---|
| `/api/status` | GET | Robot status |
| `/api/goal` | POST | Set navigation goal |
| `/api/command` | POST | Chat command |
| `/api/camera` | GET | MJPEG stream |
| `/ws/control` | WS | Real-time control |

## Roadmap
- [ ] Add real-robot demo video
- [ ] Tune Nav2 params for indoor corridors
- [ ] Add AprilTag-based precision docking

## Author
**Jude Victor A.** — [LinkedIn](https://www.linkedin.com/in/jude-victor1609) · [Portfolio](https://judeportfolio-sigma.vercel.app)
