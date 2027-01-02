"""Node implementing teleoperation control for a tank drive."""

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Joy
from basic_drive_msgs.msg import Drive


class BasicDriveTeleop(Node):
    def __init__(self) -> None:
        super().__init__("basic_drive_teleop")

        self.declare_parameter("schema", "double")

        self.drive_publisher = self.create_publisher(Drive, "set_drive", 10)
        self.joy_subscriber = self.create_subscription(Joy, "joy", self.joy_listener, 10)

    def joy_listener(self, msg: Joy) -> None:
        set_drive = Drive()

        match self.get_parameter("schema").value:
            case "double":
                set_drive.left = msg.axes[1]
                set_drive.right = msg.axes[3]
            case "single":
                forward = msg.axes[1]
                turn = msg.axes[0]

                # Left is positive and right is negative on the joysticks
                # min and max functions keep the values within -1 to 1
                set_drive.left = min(max(forward - turn, -1.0), 1.0)
                set_drive.right = min(max(forward + turn, -1.0), 1.0)

        self.drive_publisher.publish(set_drive)


def main(args=None) -> None:
    rclpy.init(args=args)
    node = BasicDriveTeleop()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
