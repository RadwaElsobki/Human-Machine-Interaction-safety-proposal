# ros2_api_node.py
import rclpy
from rclpy.node import Node
from example_interfaces.srv import Trigger


class ROS2ApiNode(Node):
    def __init__(self):
        super().__init__('ros2_api_node')

        self.cli_barcode = self.create_client(Trigger, '/get_latest_barcode')
        self.cli_door = self.create_client(Trigger, '/get_door_state')
        self.cli_ebutton = self.create_client(Trigger, '/get_ebutton_state')

        for cli, name in [
            (self.cli_barcode, '/get_latest_barcode'),
            (self.cli_door, '/get_door_state'),
            (self.cli_ebutton, '/get_ebutton_state'),
        ]:
            if not cli.wait_for_service(timeout_sec=2.0):
                self.get_logger().warn(f'Service {name} not available.')

    def call_trigger_service(self, client):
        req = Trigger.Request()
        future = client.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        if future.result() is not None and future.result().success:
            return future.result().message
        else:
            return None


# 🔧 This is what's missing:
def main(args=None):
    rclpy.init(args=args)
    node = ROS2ApiNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
