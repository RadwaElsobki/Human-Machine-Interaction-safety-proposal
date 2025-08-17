# 🤖 Bin Picking Cell Control – Challenge Project

This project simulates the control logic and touchscreen interface of an industrial **bin picking cell**. It is built using **ROS 2 Iron** and a **Flask-based HMI** to satisfy a warehouse robot integration challenge.

---

## 📦 Project Overview

The system simulates:
- 📷 Barcode scanner
- 🚪 Door handle logic
- 🛑 Emergency stop button
- 🚦 Stack-light (green/yellow/red)
- 🔗 API to accept pick requests and respond with pick success + barcode
- 🖥️ A real-time HTML-based HMI to display cell status

---

## 🔧 Dependencies

### 🐍 Python
- Python 3.10+
- pip

### 📦 Python Packages
```bash
pip install flask
```

### 🤖 ROS 2 (Iron or Humble)
- ROS 2 Iron Irwini
- Colcon build system
- ROS 2 packages used:
  - `rclpy`
  - `std_msgs`
  - `std_srvs`

> 📝 Follow [official ROS 2 installation instructions](https://docs.ros.org/en/iron/Installation.html) if needed.

---

## 🗂️ Project Structure

```
bin_picking_project/
├── app.py                  ← Flask API + ROS2 bridge
├── templates/
│   └── index.html          ← Real-time HMI
├── ros_ws/
│   ├── src/
│   │   └── pick_control/   ← ROS2 nodes
├── demo.mp4                ← Screen recording
├── README.md
```

---

## 🚀 How to Run the Project

### 1. Build ROS Workspace
```bash
cd ros_ws
colcon build
source install/setup.bash  # use setup.zsh if you're using Zsh
```


### 2. Run the ROS 2 Nodes
```bash
ros2 launch pick_control pick_launch.py
```

### 3. Start the Flask API & HMI
```bash
cd app
python3 app.py
```

### 4. Open the Web HMI
Visit in your browser:  
[http://localhost:8080](http://localhost:8080)

---

## 🔁 API Testing Examples

### ✅ Simulate a Pick Request
```bash
curl -X POST http://localhost:8080/pick \
  -H "Content-Type: application/json" \
  -d '{"pickId": 42, "quantity": 3}'
```

### ⚠️ Trigger Emergency or Open Door
```bash
curl -X POST http://localhost:8080/press_ebutton
curl -X POST http://localhost:8080/release_ebutton
curl -X POST http://localhost:8080/toggle_door
```

---

## 🧠 System Logic

### 📊 Stack-Light Status Logic

| Condition                          | System State | Stack-Light |
|-----------------------------------|--------------|-------------|
| Emergency button is **pressed**   | Emergency    | 🔴 Red      |
| Door is **open**                  | Paused       | 🟡 Yellow   |
| Door **closed** + no emergency    | Safe         | 🟢 Green    |

Implemented in the `update_stack_light()` method:

```python
def update_stack_light(self):
    if self.ebutton_pressed:
        state_label = "Emergency"
        stack = -1
    elif not self.door_closed:
        state_label = "Paused"
        stack = 1
    else:
        state_label = "Safe"
        stack = 0

    status["stack_light"] = stack
    status["system_state"] = state_label
```

---

## 🖥️ HMI Features

Live web interface displays:
- ✅ System state: Safe / Paused / Emergency
- ✅ Stack-light (green/yellow/red circle)
- ✅ Emergency button state
- ✅ Door state
- ✅ Last `/pick` request
- ✅ Pick response: success, barcode, error message
- ✅ 📷 Latest scanned barcode

---

## 📹 Video Demo

A screen-recorded demo is provided in `demo.mp4`.

---

## 🛠️ Design Decisions

- **Centralized logic** in `ROSBridge` node ensures consistency across states.
- **HTML HMI** is built with vanilla JS, no frontend frameworks.
- **Barcode simulation** uses publisher + service model.
- **Safety priority**: Emergency overrides door state.
- **Manual testing** supported via RESTful endpoints.

---

## 📚 Notes

- No actual robot or hardware simulation is needed per the challenge.
- Local git version control used.
- Optional: can be Dockerized or deployed with real barcode hardware.

---

## ✅ Requirements Checklist

| Requirement                       | Status     |
|----------------------------------|------------|
| API to accept pick calls         | ✅ Completed |
| ROS2 barcode node                | ✅ Completed |
| ROS2 door state node             | ✅ Completed |
| ROS2 emergency button node       | ✅ Completed |
| ROS2 stack-light node            | ✅ Completed |
| Flask-ROS2 bridge                | ✅ Completed |
| HTML HMI interface               | ✅ Completed |
| Real-time UI update              | ✅ Completed |
| Barcode display on HMI          | ✅ Completed |
| Logic implementation per spec   | ✅ Completed |
| Video demo                       | ✅ Completed |
| Local version control            | ✅ Completed |

---

## 📬 Contact / Questions

For questions or technical issues, feel free to contact me directly.  
Thank you for reviewing this project!
