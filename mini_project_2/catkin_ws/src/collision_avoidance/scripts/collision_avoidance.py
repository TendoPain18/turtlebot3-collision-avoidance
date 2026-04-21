#!/usr/bin/env python3
import rospy
import random
import math
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist, Point
from nav_msgs.msg import Odometry
from visualization_msgs.msg import Marker

# ===============================
# 🔧 Tunable Parameters
# ===============================
POSITION_THRESHOLD = 0.1
SAVE_DISTANCE = 0.5
COOLDOWN_SECONDS = 5.0
LINEAR_SPEED = 0.2
TURN_SPEED = 5
AVOID_DISTANCE = 0.3
FRONT_ANGLE_DEGREES = 30
RANDOM_TURN_MULTIPLIER = 0.8

# ===============================
# 🤖 Global Variables
# ===============================
visited_positions = []
current_position = (0.0, 0.0)
last_saved = None
last_move_time = None
cmd_pub = None
marker_pub = None  # Marker publisher

# ===============================
# 🚩 Check if position is visited
# ===============================
def is_position_visited(x, y):
    for vx, vy in visited_positions:
        if math.hypot(x - vx, y - vy) < POSITION_THRESHOLD:
            return True
    return False

# ===============================
# 📍 Odometry Callback
# ===============================
def odom_callback(msg):
    global current_position, last_saved, last_move_time
    pos = msg.pose.pose.position
    current_position = (pos.x, pos.y)

    if last_saved is None or math.hypot(pos.x - last_saved[0], pos.y - last_saved[1]) > SAVE_DISTANCE:
        if not is_position_visited(pos.x, pos.y):
            visited_positions.append((pos.x, pos.y))
            last_saved = (pos.x, pos.y)
            last_move_time = rospy.Time.now()
            rospy.loginfo(f"🧭 New position saved: ({pos.x:.2f}, {pos.y:.2f}) — Visited: {len(visited_positions)}")
            
            # Publish the point as a marker
            publish_marker(pos.x, pos.y)

# ===============================
# 🛑 Laser Callback (Obstacle Avoidance)
# ===============================
def laser_callback(msg):
    global last_move_time
    cmd_vel = Twist()

    # Get front-facing laser ranges
    angle = FRONT_ANGLE_DEGREES
    front_ranges = msg.ranges[0:angle] + msg.ranges[360-angle:360]
    front_ranges = [r for r in front_ranges if not math.isinf(r)]
    min_range = min(front_ranges) if front_ranges else 10.0

    # Obstacle ahead
    if min_range < AVOID_DISTANCE:
        rospy.loginfo("⚠️ Obstacle ahead. Turning to avoid.")
        cmd_vel.linear.x = 0.0
        cmd_vel.angular.z = random.uniform(-TURN_SPEED, TURN_SPEED) * RANDOM_TURN_MULTIPLIER

    # Already visited — after cooldown
    elif is_position_visited(current_position[0], current_position[1]) and \
         (rospy.Time.now() - last_move_time) > rospy.Duration(COOLDOWN_SECONDS):
        rospy.loginfo("🔁 Been here before. Turning to find new area.")
        cmd_vel.linear.x = 0.0
        cmd_vel.angular.z = random.uniform(-TURN_SPEED, TURN_SPEED) * RANDOM_TURN_MULTIPLIER

    # Move forward
    else:
        rospy.loginfo("🚀 Moving forward.")
        cmd_vel.linear.x = LINEAR_SPEED
        cmd_vel.angular.z = 0.0

    cmd_pub.publish(cmd_vel)

# ===============================
# 📍 Publish Point as Marker
# ===============================
def publish_marker(x, y):
    marker = Marker()
    marker.header.frame_id = "map"  # or "odom" depending on your coordinate system
    marker.header.stamp = rospy.Time.now()
    marker.ns = "visited_points"
    marker.id = len(visited_positions)
    marker.type = Marker.POINTS
    marker.action = Marker.ADD
    marker.pose.orientation.w = 1.0  # Keep orientation neutral

    # Set point color and size
    marker.scale.x = 0.1
    marker.scale.y = 0.1
    marker.scale.z = 0.1
    marker.color.r = 1.0
    marker.color.g = 0.0
    marker.color.b = 0.0
    marker.color.a = 1.0

    # Create a point
    point = Point()
    point.x = x
    point.y = y
    point.z = 0.0

    marker.points.append(point)

    # Publish the marker
    marker_pub.publish(marker)

# ===============================
# 🧠 Main Node Function
# ===============================
def collision_avoidance_node():
    global cmd_pub, marker_pub, last_move_time
    rospy.init_node('collision_avoidance', anonymous=True)
    last_move_time = rospy.Time.now()

    # Subscribers and Publisher
    rospy.Subscriber('/scan', LaserScan, laser_callback)
    rospy.Subscriber('/odom', Odometry, odom_callback)
    cmd_pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
    marker_pub = rospy.Publisher('/visualization_marker', Marker, queue_size=10)

    rospy.loginfo("🤖 Collision avoidance node started.")
    rospy.spin()

# ===============================
# 🔁 Run the node
# ===============================
if __name__ == '__main__':
    try:
        collision_avoidance_node()
    except rospy.ROSInterruptException:
        pass
