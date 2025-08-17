from flask import Flask, request, render_template, jsonify
import threading
import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger
from std_msgs.msg import Bool, Int32
from rclpy.executors import MultiThreadedExecutor

# Shared status dictionary for UI and API responses
status = {
    "door_closed": False,
    "emergency_pressed": False,
    "barcode": "-----",
    "stack_light": 0,
    "last_request": None,
    "last_response": None,
    "system_state": "Unknown"
}

# ROS2 Node handling all communication
class ROSBridge(Node):
    def __init__(self):
        super().__init__('api_bridge')

        self.door_closed = True
        self.ebutton_pressed = False
        self.barcode = "-----"

        self.stacklight_pub = self.create_publisher(Int32, 'stack_light', 10)
        self.create_subscription(Bool, 'door_state', self.door_callback, 10)
        self.create_subscription(Bool, 'ebutton_state', self.ebutton_callback, 10)
        self.create_subscription(Int32, 'barcode', self.barcode_callback, 10)

        self.barcode_client = self.create_client(Trigger, 'get_latest_barcode')
        self.press_client = self.create_client(Trigger, 'press_ebutton')
        self.release_client = self.create_client(Trigger, 'release_ebutton')
        self.toggle_door_client = self.create_client(Trigger, 'toggle_door')

    def door_callback(self, msg):
        self.door_closed = msg.data
        status["door_closed"] = msg.data
        self.update_stack_light()

    def ebutton_callback(self, msg):
        self.ebutton_pressed = msg.data
        status["emergency_pressed"] = msg.data
        self.update_stack_light()

    def barcode_callback(self, msg):
        self.barcode = str(msg.data)
        status["barcode"] = self.barcode


    def update_stack_light(self):
        if self.ebutton_pressed:
            state_label = "Emergency"
            stack = -1
        elif not self.door_closed:
            state_label = "Paused"
            stack = 1
        elif self.door_closed:
            state_label = "Safe"
            stack = 0
        else:
            state_label = "Unknown"
            stack = 99

        status["stack_light"] = stack
        status["system_state"] = state_label

        msg = Int32()
        msg.data = stack
        self.stacklight_pub.publish(msg)
        self.get_logger().info(f"[STACK LIGHT] {state_label} ({stack})")

    def call_trigger(self, client):
        if not client.wait_for_service(timeout_sec=2.0):
            self.get_logger().error("[ERROR] Service not available")
            return "Service not available", 500
        req = Trigger.Request()
        future = client.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        if future.result() is None:
            self.get_logger().error("[ERROR] No result returned")
            return "Service call failed", 500
        return future.result().message

    def get_barcode(self):
        if not self.barcode_client.wait_for_service(timeout_sec=2.0):
            return "00000"
        request = Trigger.Request()
        future = self.barcode_client.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        if future.result().success:
            return future.result().message
        return "00000"

# Start ROS2 in background thread
rclpy.init()
bridge = ROSBridge()
executor = MultiThreadedExecutor()
executor.add_node(bridge)
ros_thread = threading.Thread(target=executor.spin, daemon=True)
ros_thread.start()

# Flask App
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/status')
def get_status():
    return jsonify(status)

@app.route('/item_barcode')
def get_item_barcode():
    return jsonify({"item_barcode": status["barcode"]})

@app.route('/pick', methods=['POST'])
def pick():
    data = request.get_json() or request.form
    pick_id = data.get("pickId", "0")
    quantity = data.get("quantity", "1")

    status["last_request"] = {"pickId": pick_id, "quantity": quantity}

    if not bridge.door_closed:
        response = {
            "pickId": pick_id,
            "pickSuccessful": False,
            "errorMessage": "Door is open",
            "itemBarcode": None
        }
    elif bridge.ebutton_pressed:
        response = {
            "pickId": pick_id,
            "pickSuccessful": False,
            "errorMessage": "Emergency button is pressed",
            "itemBarcode": None
        }
    else:
        barcode = bridge.barcode  # ← FIXED HERE
        response = {
            "pickId": pick_id,
            "pickSuccessful": True,
            "errorMessage": None,
            "itemBarcode": barcode
        }

    status["last_response"] = response
    return jsonify(response)


@app.route('/toggle_door', methods=['POST'])
def toggle_door():
    result = bridge.call_trigger(bridge.toggle_door_client)
    bridge.door_closed = not bridge.door_closed
    status["door_closed"] = bridge.door_closed
    bridge.update_stack_light()
    return result

@app.route('/press_ebutton', methods=['POST'])
def press_ebutton():
    result = bridge.call_trigger(bridge.press_client)
    bridge.ebutton_pressed = True
    status["emergency_pressed"] = True
    bridge.update_stack_light()
    return result

@app.route('/release_ebutton', methods=['POST'])
def release_ebutton():
    result = bridge.call_trigger(bridge.release_client)
    bridge.ebutton_pressed = False
    status["emergency_pressed"] = False
    bridge.update_stack_light()
    return result

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8080, debug=True)
