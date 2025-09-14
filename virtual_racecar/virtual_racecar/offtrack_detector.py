import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
import time

class OffTrackDetector(Node):
    def __init__(self):
        super().__init__('offtrack_detector')
        self.sub = self.create_subscription(PoseStamped, '/car/pose', self.pose_callback, 10)
        self.pub = self.create_publisher(String, '/car/warning', 10)
        self.offtrack_time = None

    def pose_callback(self, msg):
        x, y = msg.pose.position.x, msg.pose.position.y
        in_track = (0 <= x <= 10) and (0 <= y <= 5)

        if not in_track:
            if self.offtrack_time is None:
                self.offtrack_time = time.time()
            elif time.time() - self.offtrack_time > 5.0:
                self.pub.publish(String(data="Penalty: Stop 3s"))
        else:
            self.offtrack_time = None

def main():
    rclpy.init()
    node = OffTrackDetector()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

