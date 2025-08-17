from fastapi import FastAPI
from ros2_api_node import ROS2ApiNode
import threading
import rclpy

app = FastAPI()
rclpy.init()
ros_node = ROS2ApiNode()

@app.get("/get_barcode")
def get_barcode():
    result = ros_node.call_trigger_service(ros_node.cli_barcode)
    return {"barcode": result}

@app.get("/get_door")
def get_door():
    result = ros_node.call_trigger_service(ros_node.cli_door)
    return {"door_state": result}

@app.get("/get_ebutton")
def get_ebutton():
    result = ros_node.call_trigger_service(ros_node.cli_ebutton)
    return {"ebutton_state": result}

def spin_ros_node():
    rclpy.spin(ros_node)

threading.Thread(target=spin_ros_node, daemon=True).start()
