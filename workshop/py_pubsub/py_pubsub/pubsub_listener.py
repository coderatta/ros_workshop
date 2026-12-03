import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class PubSubListener(Node):

    def __init__(self):
        super().__init__("pubsub_listener")
        self.sub_ = self.create_subscription(
            String, "pubsub", self.listener_callback, 10
        )

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')


def main(args=None):
    rclpy.init(args=args)
    listener = PubSubListener()
    try:
        rclpy.spin(listener)
    except KeyboardInterrupt:
        pass
    finally:
        listener.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
