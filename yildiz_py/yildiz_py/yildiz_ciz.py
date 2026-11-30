import math
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from std_srvs.srv import Empty


class YildizCizNode(Node):
    def __init__(self):
        super().__init__('yildiz_ciz_node')

        # 1. Parametre tanımlama (varsayılan: 4.0)
        self.declare_parameter('kenar', 4.0)
        self.kenar = self.get_parameter('kenar').get_parameter_value().double_value

        # Publisher ve Subscriber
        self.cmd_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.pose_sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)

        # Bonus: /clear servis istemcisi
        self.clear_client = self.create_client(Empty, '/clear')

        self.pose = None

    def pose_callback(self, msg):
        self.pose = msg

    def wait_for_pose(self):
        while rclpy.ok() and self.pose is None:
            rclpy.spin_once(self, timeout_sec=0.1)

    def clear_screen(self):
        while not self.clear_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('/clear servisi bekleniyor...')
        req = Empty.Request()
        future = self.clear_client.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        self.get_logger().info('Ekran temizlendi (/clear).')

    def stop_turtle(self):
        msg = Twist()
        self.cmd_pub.publish(msg)

    def rotate_to_angle(self, target_angle):
        """Kaplumbağayı istenen mutlak radyan açısına (target_angle) döndürür."""
        msg = Twist()
        kp = 4.0
        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.05)
            # Açı farkını [-pi, pi] aralığına normalize et
            angle_diff = math.atan2(
                math.sin(target_angle - self.pose.theta),
                math.cos(target_angle - self.pose.theta)
            )
            if abs(angle_diff) < 0.005:
                break
            msg.angular.z = kp * angle_diff
            self.cmd_pub.publish(msg)
        self.stop_turtle()
        time.sleep(0.2)

    def go_to_goal(self, goal_x, goal_y, final_theta_deg=0.0):
        """Kaplumbağayı (goal_x, goal_y) konumuna götürür ve yönünü ayarlar."""
        self.get_logger().info(f'Başlangıç konumuna gidiliyor: ({goal_x}, {goal_y})')
        msg = Twist()

        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.05)
            dx = goal_x - self.pose.x
            dy = goal_y - self.pose.y
            distance = math.hypot(dx, dy)

            if distance < 0.05:
                break

            desired_theta = math.atan2(dy, dx)
            angle_diff = math.atan2(
                math.sin(desired_theta - self.pose.theta),
                math.cos(desired_theta - self.pose.theta)
            )

            # Önce hedefe yönel, sonra ilerle
            if abs(angle_diff) > 0.1:
                msg.linear.x = 0.0
                msg.angular.z = 3.0 * angle_diff
            else:
                msg.linear.x = min(2.0 * distance, 2.0)
                msg.angular.z = 4.0 * angle_diff

            self.cmd_pub.publish(msg)

        self.stop_turtle()
        time.sleep(0.2)

        # İstenen bitiş açısına (0 derece) dön
        self.rotate_to_angle(math.radians(final_theta_deg))
        self.get_logger().info(f'Konum tamamlandı. Yön: {final_theta_deg} derece.')

    def move_forward(self, distance):
        """Mevcut yönde tam olarak 'distance' birim ileri gider."""
        start_x = self.pose.x
        start_y = self.pose.y
        msg = Twist()

        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.02)
            traveled = math.hypot(self.pose.x - start_x, self.pose.y - start_y)
            remaining = distance - traveled

            if remaining <= 0.01:
                break

            # Hedefe yaklaştıkça yavaşlayarak hassas duruş sağlar
            msg.linear.x = max(0.3, min(2.0, 2.5 * remaining))
            msg.angular.z = 0.0
            self.cmd_pub.publish(msg)

        self.stop_turtle()
        time.sleep(0.2)

    def rotate_relative(self, angle_deg):
        """Mevcut açıdan 'angle_deg' derece kadar sola (+) döner."""
        target_angle = self.pose.theta + math.radians(angle_deg)
        self.rotate_to_angle(target_angle)

    def draw_star(self):
        self.wait_for_pose()

        # 1. Başlangıç noktasına (3.0, 3.0) git ve açıyı 0° yap
        self.go_to_goal(3.0, 3.0, 0.0)

        # 2. Bonus: Çizime başlamadan önce ekranı temizle
        self.clear_screen()

        # 3. 5 köşeli yıldız çizimi (5 kez kenar kadar ileri, 144° sola dön)
        self.get_logger().info(f'Yıldız çiziliyor (kenar={self.kenar})...')
        for i in range(5):
            self.get_logger().info(f'Kenar {i + 1}/5 çiziliyor...')
            self.move_forward(self.kenar)
            self.rotate_relative(144.0)

        self.get_logger().info('Yıldız çizimi tamamlandı!')


def main(args=None):
    rclpy.init(args=args)
    node = YildizCizNode()
    try:
        node.draw_star()
    except KeyboardInterrupt:
        pass
    finally:
        node.stop_turtle()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
