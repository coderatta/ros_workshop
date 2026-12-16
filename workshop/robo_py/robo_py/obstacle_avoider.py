"""Aula 1 — obstacle_avoider.

Lê o lidar (/scan) e publica velocidades (/cmd_vel): anda para frente e
gira no lugar quando há um obstáculo dentro de um cone à frente do robô.
Complete os TODO 1 a 4.
Rode com: ros2 run robo_py obstacle_avoider --ros-args -p use_sim_time:=true
"""

import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist, TwistStamped


class ObstacleAvoider(Node):

    def __init__(self):
        super().__init__("obstacle_avoider")
        self.max_speed = self.declare_parameter(
            "max_speed", 0.15
        ).value  # m/s (o Burger vai até ~0.22)
        self.turn_speed = self.declare_parameter("turn_speed", 0.8).value  # rad/s
        self.safe_distance = self.declare_parameter("safe_distance", 0.5).value  # m
        self.cone_deg = self.declare_parameter(
            "cone_deg", 30.0
        ).value  # meia-abertura do cone, em graus

        self.use_stamped = self.declare_parameter(
            "use_stamped", True
        ).value  # TwistStamped (True) ou Twist (False)
        msg_type = TwistStamped if self.use_stamped else Twist
        self.pub = self.create_publisher(msg_type, "cmd_vel", 10)
        self.sub = self.create_subscription(
            LaserScan, "scan", self.on_scan, qos_profile_sensor_data
        )

    def on_scan(self, scan):
        half_cone = math.radians(self.cone_deg)
        min_dist = math.inf
        cmd = Twist()

        for i, r in enumerate(scan.ranges):
            radius_angle = scan.angle_min + i * scan.angle_increment
            angle = math.atan2(math.sin(radius_angle), math.cos(radius_angle))

            if abs(angle) <= half_cone:
                if math.isfinite(r) and scan.range_min <= r <= scan.range_max:
                    if r < min_dist:
                        min_dist = r

        if min_dist < self.safe_distance:
            cmd.linear.x = 0.0
            cmd.angular.z = self.turn_speed
        else:
            cmd.angular.z = 0.0
            cmd.linear.x = self.max_speed
        self.publish(cmd)

    def publish(self, cmd):
        """Pronto: publica cmd no tipo certo para o robô."""
        if self.pub is None:
            return
        if self.use_stamped:
            msg = TwistStamped()
            msg.header.stamp = self.get_clock().now().to_msg()
            msg.header.frame_id = "base_link"
            msg.twist = cmd
            self.pub.publish(msg)
        else:
            self.pub.publish(cmd)


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoider()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
