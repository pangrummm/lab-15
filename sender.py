#!/usr/bin/env python3

import rospy                      # Import rospy to use ROS functionalities
from std_msgs.msg import Int32    # Import the message type (Int32) to publish integers

# Step 1: Initialize a ROS node named 'sender_node'
rospy.init_node('sender_node')

# Step 2: Create a publisher that will publish to the '/box' topic
# - Message type: std_msgs/Int32
# - Queue size: 10 means buffering up to 10 messages if subscriber is slow
pub = rospy.Publisher('/box', Int32, queue_size=10)

# Step 3: Set the publishing rate
# - We want to send a message every 3 seconds
# - So, frequency = 1 message every 3 seconds = 1/3 Hz
rate = rospy.Rate(1/3)  # 1 message every 3 seconds

# Step 4: Initialize a counter starting from 0
count = 0

# Step 5: Create a loop that keeps publishing messages
# - rospy.is_shutdown() returns False until the node is told to shut down
while not rospy.is_shutdown():
    # Log the message to terminal (optional for user feedback)
    rospy.loginfo(f"Sending: {count}")
    
    # Publish the current count
    pub.publish(count)
    
    # Increment the count for next time
    count += 1
    
    # Sleep for the remaining time to enforce 3-second intervals
    rate.sleep()

