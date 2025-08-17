import rclpy 
from rclpy.node import Node 
from std_msgs.msg import Bool
from std_srvs.srv import Trigger

class DoorNode(Node):
    def __init__(self):
        super().__init__('door_node')

        self.door_closed = True 
        self.publisher_= self.create_publisher(Bool , 'door_state',10)
        self.timer = self.create_timer(1.0, self.publish_state)

        self.srv = self.create_service(Trigger,'toggle_door', self.toggle_door_callback)
        self.get_logger().info('DoorNode started : initial state is closed')

    def publish_state(self):
            msg = Bool()
            msg.data = self.door_closed
            self.publisher_.publish(msg)


    def toggle_door_callback(self, request, response):
            self.door_closed = not self.door_closed
            response.success = True 
            response.message = f'door is now {"CLOSED" if self.door_closed else "OPEN"}'
            self.get_logger().info(response.message)
            return response
        
def main(args=None):
    rclpy.init(args=args)
    node = DoorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()


        
