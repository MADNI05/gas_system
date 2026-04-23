import rclpy
from rclpy.node import Node
import serial
from std_msgs.msg import Int32

class GasSensorNode(Node):
    def __init__(self):
        super().__init__('gas_sensor_node')

        self.publisher_ = self.create_publisher(Int32, 'gas_level', 10)
        self.ser = serial.Serial('/dev/ttyUSB0', 9600)

        self.timer = self.create_timer(0.5, self.read_serial)

    def read_serial(self):
        try:
            data = self.ser.readline().decode().strip()
            value = int(data)

            msg = Int32()
            msg.data = value

            self.publisher_.publish(msg)
            self.get_logger().info(f"Gas: {value}")

        except:
            pass

def main():
    rclpy.init()
    node = GasSensorNode()
    rclpy.spin(node)
    rclpy.shutdown()
