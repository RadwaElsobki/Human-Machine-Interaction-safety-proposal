import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool
from std_srvs.srv import Trigger

class EButtonNode(Node):
    def __init__(self):
        super().__init__('ebutton_node')
        self.ebutton_pressed = False  # Initial state: released

        self.publisher_ = self.create_publisher(Bool, 'ebutton_state', 10)
        self.timer = self.create_timer(0.5, self.publish_state)

        self.create_service(Trigger, 'press_ebutton', self.press_ebutton_callback)
        self.create_service(Trigger, 'release_ebutton', self.release_ebutton_callback)

        self.get_logger().info("EButton node is running...")

    def press_ebutton_callback(self, request, response):
        self.ebutton_pressed = True
        self.get_logger().info("E-button PRESSED (set to True)")
        self.publish_state()
        response.success = True
        response.message = 'E-button pressed.'
        return response

    def release_ebutton_callback(self, request, response):
        self.ebutton_pressed = False
        self.get_logger().info("E-button RELEASED (set to False)")
        self.publish_state()
        response.success = True
        response.message = 'E-button released.'
        return response

    def publish_state(self):
        msg = Bool()
        msg.data = self.ebutton_pressed
        self.publisher_.publish(msg)
        self.get_logger().info(f"Published ebutton state: {self.ebutton_pressed}")


def main(args=None):
    rclpy.init(args=args)
    node = EButtonNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
