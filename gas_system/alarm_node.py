import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class AlarmNode(Node):
    def __init__(self):
        super().__init__('alarm_node')

        self.subscription = self.create_subscription(
            String,
            'gas_status',
            self.callback,
            10)

    def callback(self, msg):
        if msg.data == "DANGER":
            self.get_logger().warn("🚨 GAZ DANGEREUX !!!")
        elif msg.data == "WARNING":
            self.get_logger().info("⚠️ Attention")
        else:
            self.get_logger().info("✅ Safe")

def main():
    rclpy.init()
    node = AlarmNode()
    rclpy.spin(node)
    rclpy.shutdown()
