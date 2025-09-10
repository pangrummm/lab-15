#!/usr/bin/env python3

import rospy
from std_msgs.msg import Int32

def box_callback(msg):
    rospy.loginfo(f"Received: {msg.data}")

rospy.init_node('receiver_node')

sub = rospy.Subscriber('/box', Int32, box_callback)

rospy.spin()

