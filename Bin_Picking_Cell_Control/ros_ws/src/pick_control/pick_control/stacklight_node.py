import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool, Int32

class StackLightNode(Node):
    def __init__(self):
        super().__init__('stacklight_node')

        # Internal states
        self.door_closed = True
        self.emergency_pressed = False

        # Publisher for stack light status
        self.stack_pub = self.create_publisher(Int32, 'stack_light', 10)

        # Subscriptions to door and emergency button state
        self.create_subscription(Bool, 'door_state', self.door_callback, 10)
        self.create_subscription(Bool, 'ebutton_state', self.ebutton_callback, 10)

        self.get_logger().info('✅ StackLightNode is running and computing system state...')

    def door_callback(self, msg):
        self.door_closed = msg.data
        self.update_stack_light()

    def ebutton_callback(self, msg):
        self.emergency_pressed = msg.data
        self.update_stack_light()

    def update_stack_light(self):
        status = Int32()
        if self.emergency_pressed:
            status.data = -1
            self.get_logger().info("🔴 Emergency state – stack light RED")
        elif not self.door_closed:
            status.data = 1
            self.get_logger().info("🟡 Door open – stack light YELLOW (Paused)")
        else:
            status.data = 0
            self.get_logger().info("🟢 Operational – stack light GREEN")
        
        self.stack_pub.publish(status)

def main(args=None):
    rclpy.init(args=args)
    node = StackLightNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
