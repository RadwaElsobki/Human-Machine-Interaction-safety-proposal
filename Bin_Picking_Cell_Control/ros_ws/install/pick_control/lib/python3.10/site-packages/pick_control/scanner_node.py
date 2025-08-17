import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32, Bool
from example_interfaces.srv import Trigger
import random

class ScannerNode(Node):
    def __init__(self):
        super().__init__('scanner_node')

        self.door_closed = True
        self.ebutton_pressed = False
        self.last_barcode = 0
        self.publisher_ = self.create_publisher(Int32, 'barcode', 10)
        self.create_subscription(Bool, 'door_state', self.door_callback, 10)
        self.create_subscription(Bool, 'ebutton_state', self.ebutton_callback, 10)
        self.srv = self.create_service(Trigger, 'get_latest_barcode', self.get_latest_barcode_callback)
        self.timer = self.create_timer(1.0, self.publish_barcode)
        self.get_logger().info('ScannerNode started')

    def door_callback(self, msg):
        self.door_closed = msg.data

    def ebutton_callback(self, msg):
        self.ebutton_pressed = msg.data

    def publish_barcode(self):
        if self.door_closed and not self.ebutton_pressed:
            self.last_barcode = random.randint(10000, 99999)
            self.publisher_.publish(Int32(data=self.last_barcode))
            self.get_logger().info(f'Published barcode: {self.last_barcode}')
        else:
            self.get_logger().info('Not publishing barcode: system not operational')

    def get_latest_barcode_callback(self, request, response):
        response.success = True
        response.message = str(self.last_barcode)
        self.get_logger().info(f'Service request: returning barcode {self.last_barcode}')
        return response

def main(args=None):
    rclpy.init(args=args)
    node = ScannerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
