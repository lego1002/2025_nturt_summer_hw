import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist
import time

class PenaltyManager(Node):
    def __init__(self):
        super().__init__('penalty_manager')
        self.sub = self.create_subscription(String, '/car/warning', self.warning_callback, 10)
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.penalty_active = False
        self.release_time = 0

        self.timer = self.create_timer(0.1, self.check_penalty)

    def warning_callback(self, msg):
        if "Penalty" in msg.data and not self.penalty_active:
            self.penalty_active = True
            self.release_time = time.time() + 3.0
            self.get_logger().warn("Penalty applied! Stopping car for 3s.")

    def check_penalty(self):
        if self.penalty_active:
            stop = Twist()  # 全部零速
            self.cmd_pub.publish(stop)
            if time.time() >= self.release_time:
                self.penalty_active = False
                self.get_logger().info("Penalty released.")

def main():
    rclpy.init()
    node = PenaltyManager()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

