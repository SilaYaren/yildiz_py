import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from std_srvs.srv import Empty


def aci_farki(hedef, mevcut):
    fark = hedef - mevcut
    return math.atan2(math.sin(fark), math.cos(fark))


def sinirla(deger, alt, ust):
    return max(alt, min(ust, deger))


class YildizCiz(Node):
    def __init__(self):
        super().__init__('yildiz_ciz')
        self.declare_parameter('kenar', 4.0)
        self.kenar = float(self.get_parameter('kenar').value)
        self.pose = None
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.create_subscription(Pose, '/turtle1/pose', self.pose_cb, 10)
        self.clear_client = self.create_client(Empty, '/clear')

    def pose_cb(self, msg):
        self.pose = msg

    def bekle(self):
        rclpy.spin_once(self, timeout_sec=0.1)

    def hareket(self, ileri=0.0, don=0.0):
        msg = Twist()
        msg.linear.x = float(ileri)
        msg.angular.z = float(don)
        self.pub.publish(msg)

    def yone_don(self, hedef):
        while rclpy.ok():
            self.bekle()
            hata = aci_farki(hedef, self.pose.theta)
            if abs(hata) < 0.005:
                break
            self.hareket(don=sinirla(4.0 * hata, -2.5, 2.5))
        self.hareket()

    def go_to_goal(self, x, y):
        while rclpy.ok():
            self.bekle()
            dx = x - self.pose.x
            dy = y - self.pose.y
            mesafe = math.hypot(dx, dy)
            if mesafe < 0.03:
                break
            hata = aci_farki(math.atan2(dy, dx), self.pose.theta)
            ileri = min(1.5 * mesafe, 2.0) if abs(hata) < 0.3 else 0.0
            self.hareket(ileri, 4.0 * hata)
        self.hareket()

    def ileri_git(self, uzunluk, yon):
        x0, y0 = self.pose.x, self.pose.y
        while rclpy.ok():
            self.bekle()
            kalan = uzunluk - math.hypot(self.pose.x - x0, self.pose.y - y0)
            if kalan < 0.01:
                break
            hata = aci_farki(yon, self.pose.theta)
            self.hareket(sinirla(1.5 * kalan, 0.1, 2.0), 4.0 * hata)
        self.hareket()

    def ekrani_temizle(self):
        self.clear_client.wait_for_service()
        future = self.clear_client.call_async(Empty.Request())
        rclpy.spin_until_future_complete(self, future)

    def calistir(self):
        while rclpy.ok() and self.pose is None:
            self.bekle()
        self.go_to_goal(3.0, 3.0)
        self.yone_don(0.0)
        self.ekrani_temizle()
        for i in range(5):
            self.ileri_git(self.kenar, math.radians(144 * i))
            self.yone_don(math.radians(144 * (i + 1)))
        self.get_logger().info('Yildiz tamamlandi!')


def main():
    rclpy.init()
    YildizCiz().calistir()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
