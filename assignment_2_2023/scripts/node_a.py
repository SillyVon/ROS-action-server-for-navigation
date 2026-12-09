#! /usr/bin/env python
""""
.. module::Node_A User interface 
    
    :platform: Unix

    :synppsis: This module is the user interface for the robot controller. It allows the user to set a goal for the robot to reach and to cancel the goal if needed. The user can also request the robot's current position and velocity.

.. moduleauthor:: Yazan Kayali

subscribes to: 
    /odom

Publishes to:
    /RobotState

client : 
    /reaching_goal

"""

from __future__ import print_function
import rospy
# Brings in the SimpleActionClient
import actionlib
import actionlib.msg
# Brings in the messages used by the Planning action including the goal message and the result message.
import assignment_2_2023.msg
from assignment_2_2023.msg import RobotState, PlanningFeedback
from geometry_msgs.msg import Twist, Point, Pose
from actionlib_msgs.msg import GoalStatus
from nav_msgs.msg import Odometry
import sys


def send_goal(client, x, y):
    """
    Sending goal function

    This function takes the arguments and sends the goal to the action server

    Args: 
        client (SimpleActionClient): the client object used to send the goal to the action server
        x (float): the x coordinate of the goal
        y (float): the y coordinate of the goal
    """

    # Creates a goal to send to the action server.
    goal = assignment_2_2023.msg.PlanningGoal()
    goal.target_pose.pose.position.x = x
    goal.target_pose.pose.position.y = y

    # Sends the goal to the action server.
    client.send_goal(goal)


def goal_cancel_(client):
    """
    Cancelling goal function

    This function cancels the goal that has been sent to the action server

    Args: 
        client (SimpleActionClient): the client object used to send the goal to the action server
    """

    # send a cancel goal request
    client.cancel_goal()

    # Wait for the cancellation to be processed
    cancel_state = client.wait_for_result()

    if cancel_state:
        print("Goal has been cancelled.")
    else:
        print("Failed to cancel the goal")


def odom_callback(odom_msg, robot_state_pub):

    """
    Odometry callback function

    This function extracts the position and velocity information from the odometry message and publishes it on the RobotState topic

    Args:
        odom_msg (Odometry): the odometry message containing the position and velocity information
        robot_state_pub (Publisher): the publisher object used to publish the position and velocity information on the RobotState topic
    """

     # Extract position and velocity information from the odom message
    x = odom_msg.pose.pose.position.x
    y = odom_msg.pose.pose.position.y
    vel_x = odom_msg.twist.twist.linear.x
    vel_z = odom_msg.twist.twist.angular.z

    # Publish the position and velocity on the RobotState topic
    # Write the message
    robot_state_msg = RobotState(x=x, y=y, vel_x=vel_x, vel_z=vel_z) 
    # Publish the message   
    robot_state_pub.publish(robot_state_msg)  

   

def main():
    """
    Initializes the node, publishes the robot state from odometry and
    lets the user set or cancel a goal from the terminal.
    """
    rospy.init_node('robot_controller')
    client = actionlib.SimpleActionClient('/reaching_goal', assignment_2_2023.msg.PlanningAction)
    client.wait_for_server()
    robot_state_pub = rospy.Publisher('/RobotState', RobotState, queue_size=10)
    rospy.Subscriber('/odom', Odometry, odom_callback, robot_state_pub, queue_size=1)

    while not rospy.is_shutdown():
        try:
            x = float(input("Enter the x coordinate: "))
            y = float(input("Enter the y coordinate: "))
        except ValueError:
            print("Please enter a number.")
            continue
        send_goal(client, x, y)

        while not rospy.is_shutdown() and client.get_state() in (GoalStatus.PENDING, GoalStatus.ACTIVE):
            answer = input("Type 'c' to cancel, or press Enter to check the status: ")
            if answer.strip().lower() == 'c':
                goal_cancel_(client)
                break
        if client.get_state() == GoalStatus.SUCCEEDED:
            print("Goal reached.")


if __name__ == '__main__':
    try:
        main()
    except rospy.ROSInterruptException:
        print("Program interrupted before completion", file=sys.stderr)
        pass
