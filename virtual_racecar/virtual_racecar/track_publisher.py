import rclpy
from rclpy.node import Node
from visualization_msgs.msg import Marker
from geometry_msgs.msg import Point


class TrackPublisher(Node):
    def __init__(self):
        super().__init__('track_publisher')
        self.pub = self.create_publisher(Marker, '/track_boundary', 10)
        self.timer = self.create_timer(1.0, self.publish_track)

    def publish_track(self):
        marker = Marker()
        marker.header.frame_id = "map"
        marker.header.stamp = self.get_clock().now().to_msg()
        marker.ns = "track"
        marker.id = 0
        marker.type = Marker.LINE_STRIP
        marker.action = Marker.ADD
        marker.scale.x = 0.1
        marker.color.a = 1.0
        marker.color.r = 1.0
        marker.color.g = 1.0
        marker.color.b = 0.0  # 黃色線

        # 定義矩形 (0,0) → (10,0) → (10,5) → (0,5) → (0,0)
        pts = [(0, 0), (10, 0), (10, 5), (0, 5), (0, 0)]
        for (x, y) in pts:
            p = Point()
            p.x, p.y, p.z = float(x), float(y), 0.0
            marker.points.append(p)

        self.pub.publish(marker)


def main():
    rclpy.init()
    node = TrackPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

