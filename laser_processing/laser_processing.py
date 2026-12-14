import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan


class LaserProcessingNode(Node):
    def __init__(self) -> None:
        super().__init__("laser_processing")
        self.declare_parameter("scan_topic", "/scan")

        scan_topic = self.get_parameter("scan_topic").value
        self.subscription = self.create_subscription(
            LaserScan,
            scan_topic,
            self.process_scan,
            qos_profile_sensor_data,
        )
        self.get_logger().info(f"Subscribed to {scan_topic}")

    def process_scan(self, scan: LaserScan) -> None:
        valid_ranges = (
            float(
                distance
            )  # sensor_msgs kaze da je `scan.ranges` tipa float_32[] ali nema type hintove za python
            for distance in scan.ranges
            if math.isfinite(distance) and scan.range_min <= distance <= scan.range_max
        )
        nearest = min(valid_ranges, default=None)
        if nearest is None:
            self.get_logger().warning("No lidar in this scan")
            return
        self.get_logger().info(f"Nearest valid distance: {nearest:.3f} m")


def main(args: list[str] | None = None) -> None:
    rclpy.init(args=args)
    node = LaserProcessingNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt, rclpy.executors.ExternalShutdownException:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
