import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class PubSubTalker(Node):

    def __init__(self):
        super().__init__("pubsub_talker")
        self.pub_ = self.create_publisher(String, "pubsub", 10)
        self.timer_ = self.create_timer(0.5, self.timer_callback)
        self.i_ = 0

    def timer_callback(self):
        msg = String()
        msg.data = f"Hello World: {self.i_}!"
        self.pub_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i_ += 1


def main(args=None):
    rclpy.init(args=args)
    talker = PubSubTalker()
    try:
        rclpy.spin(talker)
    except KeyboardInterrupt:
        pass
    finally:
        talker.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
