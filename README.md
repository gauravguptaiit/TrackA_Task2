#### Nav2 Costmap Configuration & Goal Navigation

## Project Overview:

This project demonstrates the configuration and usage of the ROS2 Navigation Stack (Nav2) for autonomous navigation of a rover with a custom footprint. The objective is to ensure safe navigation through a static environment while maintaining a minimum distance from obstacles.
The project includes:
Custom Nav2 costmap configuration file (nav2_params.yaml)
Python-based Action Client to send navigation goals
Proper safety tuning using inflation layers

## Key Concepts Used:

ROS2 Nodes and Action Interfaces
Nav2 Navigation Stack
Costmaps (Global and Local)
Robot Footprint Modelling
Inflation Layer for Obstacle avoidance
Asynchronous Goal handling

## System Architecture:

The navigation pipeline consists of:
Global Planner : Generates path using global costmap
Local Planner (Controller) : Executes motion using local costmap
Costmaps : Represent environment with obstacle costs
Action Client : Sends navigation goals to Nav2

## Nav2 Configuration: 

Robot Footprint :
	The robot footprint is defined as a rectangular shape of 1.0m × 0.8m:
	[[0.5, 0.4], [0.5, -0.4], [-0.5, -0.4], [-0.5, 0.4]]
	This allows accurate collision detection based on the robot's physical dimensions.
Inflation Layer :
	1. inflation_radius = 0.5
	    Ensures the robot maintains a minimum distance of 0.5 meters from obstacles
	2. cost_scaling_factor = 3.0
	    Controls how quickly obstacle cost decays with distance
Costmaps :
       1. Global Costmap
	   Used for long-range path planning
	2. Local Costmap
	    used for real-time obstacle avoidance

## Action Client Implementation: 
 
A Python Action Client is implemented to send navigation goals using the NavigateToPose interface.
Functionality: 
Connects to Nav2 action server
Sends goal position (x,y,orientation)
Recieves Execution status asynchronously

## Conclusion:

This project successfully demonstrates safe and configurable autonomous navigation using ROS2 Nav2. By tuning costmaps and using Action interfaces, the rover is able to navigate efficiently while maintaining safe distances from obstacles.
