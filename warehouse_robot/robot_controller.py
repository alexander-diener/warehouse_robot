import math

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import TwistStamped
from sensor_msgs.msg import LaserScan


class RobotController(Node):
    def __init__(self):
        super().__init__('robot_controller')

        self.cmd_pub = self.create_publisher(
            TwistStamped,
            '/cmd_vel',
            10
        )

        self.scan_sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )

        self.front_distance = float('inf')

        self.timer = self.create_timer(0.1, self.control_loop)

        self.get_logger().info('Robot controller with LaserScan started')

    def scan_callback(self, msg: LaserScan):
        ranges = list(msg.ranges)

        valid_ranges = [
            r for r in ranges
            if not math.isinf(r) and not math.isnan(r)
        ]

        if not valid_ranges:
            self.front_distance = float('inf')
            return

        # TurtleBot3 LaserScan usually has 360 values.
        # We take a small sector in front of the robot.
        center_index = len(ranges) // 2
        sector_width = 20

        front_ranges = ranges[
            max(0, center_index - sector_width):
            min(len(ranges), center_index + sector_width)
        ]

        front_valid = [
            r for r in front_ranges
            if not math.isinf(r) and not math.isnan(r)
        ]

        if front_valid:
            self.front_distance = min(front_valid)
        else:
            self.front_distance = float('inf')

    def control_loop(self):
        msg = TwistStamped()

        if self.front_distance < 0.6:
            # Obstacle ahead: stop moving forward and turn
            msg.twist.linear.x = 0.0
            msg.twist.angular.z = 0.5
            self.get_logger().info(
                f'Obstacle detected: {self.front_distance:.2f} m. Turning...'
            )
        else:
            # Path is clear: move forward
            msg.twist.linear.x = 0.2
            msg.twist.angular.z = 0.0

        self.cmd_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    node = RobotController()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
