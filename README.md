# ROS Action Server for Robot Navigation

A ROS 1 package (Python) in which a simulated mobile robot drives to a target set by the user, avoiding obstacles, in Gazebo. Built for the Research Track II course, Master’s in Robotics Engineering, University of Genoa.

**Documentation:** https://sillyvon.github.io/RT-II-Assignment-Doc/

## What I built

| Node | Role |
|---|---|
| `node_a.py` | Action client: set or cancel a target from the terminal; publishes `x`, `y`, `vel_x`, `vel_z` from `/odom` on `/RobotState` |
| `node_b.py` | Service `/last_target`: prints the last target sent |
| `node_c.py` | Service `/distance_from_goal`: prints the distance to the target and the average speed |

## Navigation (course base package)

| Node | Role |
|---|---|
| `bug_as.py` | Action server `/reaching_goal` running a Bug0 algorithm |
| `go_to_point_service.py` | Drives towards the target |
| `wall_follow_service.py` | Follows obstacle walls using the laser scan |

The package also defines the `Planning.action` action and the `RobotState.msg` message.

## Requirements

ROS Noetic with Gazebo, RViz and `xacro`.

## Build

```bash
mkdir -p ~/ros_ws/src
cd ~/ros_ws/src
git clone https://github.com/SillyVon/RT-Assignment-II-_-2023.git
cd ~/ros_ws
catkin_make
source devel/setup.bash
```

## Run

Start the simulation and the navigation nodes:

```bash
roslaunch assignment_2_2023 assignment1.launch
```

In a second terminal (source the workspace first), start the user interface:

```bash
rosrun assignment_2_2023 node_a.py
```

In a third terminal, query the services:

```bash
rosservice call /last_target "data: true"
rosservice call /distance_from_goal "data: true"
```

The results are printed in the launch terminal. The number of velocity samples used for the average is set by `avg_window_size` in `assignment1.launch` (default: 10).

`node_a.py` must be running for `/distance_from_goal` to receive the robot state.

## Jupyter interface

`user_interface_notebook.ipynb` offers a graphical way to send and cancel goals with widgets, and plots reached and cancelled goals. It needs `ipywidgets`, `jupyros`, `ipympl`, `matplotlib`, `numpy` and `colorama`. Start Jupyter from a terminal where the workspace is sourced, with the simulation already running.
