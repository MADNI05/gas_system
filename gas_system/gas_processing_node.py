import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32, String

class GasProcessingNode(Node):
    def __init__(self):
        super().__init__('gas_processing_node')

        self.subscription = self.create_subscription(
            Int32,
            'gas_level',
            self.callback,
            10)

        self.publisher_ = self.create_publisher(String, 'gas_status', 10)

    def callback(self, msg):
        value = msg.data

        if value < 200:
            status = "SAFE"
        elif value < 400:
            status = "WARNING"
        else:
            status = "DANGER"

        out = String()
        out.data = status

        self.publisher_.publish(out)
        self.get_logger().info(status)

def main():
    rclpy.init()
    node = GasProcessingNode()
    rclpy.spin(node)
    rclpy.shutdown()
