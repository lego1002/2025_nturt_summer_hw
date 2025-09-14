import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseStamped
from visualization_msgs.msg import Marker
from std_msgs.msg import String
import math


class CarController(Node):
    def __init__(self):
        super().__init__('car_controller')

        # 訂閱鍵盤控制訊息
        self.sub = self.create_subscription(Twist, '/cmd_vel', self.cmd_callback, 10)

        # 訂閱偏離警告
        self.warning_sub = self.create_subscription(String, '/car/warning', self.warning_callback, 10)

        # 發布車子的位置與顯示
        self.pose_pub = self.create_publisher(PoseStamped, '/car/pose', 10)
        self.marker_pub = self.create_publisher(Marker, '/car/marker', 10)

        # 車子狀態
        self.x, self.y, self.yaw = 5.0, 2.5, 0.0   # 初始位置 (賽道中心)
        self.vx, self.vyaw = 0.0, 0.0              # 速度、角速度
        self.offtrack = False

        # 定時更新位置
        self.timer = self.create_timer(0.1, self.update_pose)

    def cmd_callback(self, msg: Twist):
        """接收鍵盤控制輸入"""
        self.vx = msg.linear.x
        self.vyaw = msg.angular.z

    def warning_callback(self, msg: String):
        """接收偏離警告，改變顏色"""
        if "Penalty" in msg.data:
            self.offtrack = True
        else:
            self.offtrack = False

    def update_pose(self):
        """更新車子位置與 RViz 顯示"""
        dt = 0.1
        # 更新姿態
        self.yaw += self.vyaw * dt
        self.x += self.vx * dt * math.cos(self.yaw)
        self.y += self.vx * dt * math.sin(self.yaw)

        # 發布 Pose
        pose = PoseStamped()
        pose.header.frame_id = "map"
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.pose.position.x = self.x
        pose.pose.position.y = self.y

        # 只考慮 Z 軸旋轉 (Yaw)
        qz = math.sin(self.yaw / 2.0)
        qw = math.cos(self.yaw / 2.0)
        pose.pose.orientation.x = 0.0
        pose.pose.orientation.y = 0.0
        pose.pose.orientation.z = qz
        pose.pose.orientation.w = qw

        self.pose_pub.publish(pose)

        # 發布 Marker（車子方塊）
        marker = Marker()
        marker.header.frame_id = "map"
        marker.header.stamp = self.get_clock().now().to_msg()
        marker.type = Marker.CUBE
        marker.action = Marker.ADD
        marker.scale.x = 0.5
        marker.scale.y = 0.3
        marker.scale.z = 0.2
        marker.pose.position.x = self.x
        marker.pose.position.y = self.y
        marker.pose.position.z = 0.1

        marker.pose.orientation.x = 0.0
        marker.pose.orientation.y = 0.0
        marker.pose.orientation.z = qz
        marker.pose.orientation.w = qw

        marker.color.a = 1.0
        if self.offtrack:
            marker.color.r = 1.0  # 紅色（偏離賽道）
            marker.color.g = 0.0
            marker.color.b = 0.0
        else:
            marker.color.r = 0.0
            marker.color.g = 1.0  # 綠色（正常）
            marker.color.b = 0.0

        self.marker_pub.publish(marker)


def main():
    rclpy.init()
    node = CarController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

