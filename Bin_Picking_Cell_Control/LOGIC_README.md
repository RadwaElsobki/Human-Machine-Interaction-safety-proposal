
# 🧠 System Logic Overview – Bin Picking Cell

This document explains the logic used in the bin picking control system, including safety mechanisms and the interaction between ROS2 nodes, the Flask API, and the HMI.

---

## 🛡️ Safety Logic: Emergency Button & Door Sensors

The system implements realistic industrial safety logic using **sensor-based inputs** from the door and emergency button. These are critical to ensure safe operation of the bin picking cell and prevent hazardous behavior.

---

### 🚪 Door Open/Closed Logic (Sensor-Based)

The door state is determined using a **Boolean sensor** (e.g., magnetic switch or proximity sensor) publishing to the `door_state` ROS2 topic.

| Sensor Value | Interpreted State | System Action         | Stack Light |
|--------------|-------------------|------------------------|-------------|
| `True`       | Door Closed       | Pick allowed           | 🟢 Green    |
| `False`      | Door Open         | Pick blocked (Paused)  | 🟡 Yellow   |

#### 🔄 System Behavior:
- The `door_node` publishes the door state continuously.
- The Flask API reads the latest state via the `ROSBridge` node.
- If the door is **open**, pick requests are **rejected**, and the system enters a **paused** state.
- If the door is **closed**, normal operation is allowed.

This logic simulates physical safety interlocks common in robotic work cells, where systems are automatically halted if an operator opens an access door.

---

### 🛑 Emergency Button (Non-Toggle)

The emergency button (published on `ebutton_state`) behaves as a **latched safety input**, not a toggle. This is consistent with standard industrial emergency stop designs.

#### 🚨 Design Choices:
- **Pressing the e-button** triggers an emergency state:
  - Pick requests are blocked
  - Stack light turns 🔴 Red
- **Releasing the e-button** must be done via a separate action to resume operation

#### 🔧 Implementation:
- `/press_ebutton` simulates pressing the emergency stop.
- `/release_ebutton` simulates manually resetting the stop.
- This behavior avoids unintended reactivation and respects standard safety workflows.

---

## 🔄 ROS2 ↔️ API ↔️ HMI Communication Flow

```mermaid
graph TD
    A[ROS2 Nodes] -->|door_state, ebutton_state, barcode| B[ROSBridge (rclpy)]
    B -->|Updates status dict| C[Flask API]
    C -->|/status, /pick, /item_barcode| D[HMI Web Interface]
    C -->|Trigger services| A
```

### Components:
- **ROS2 Nodes** publish:
  - Door state (`Bool`)
  - Emergency state (`Bool`)
  - Barcode (`Int32`)
- **ROSBridge** subscribes to topics and updates the shared `status` dictionary.
- **Flask API** reads and serves this status to the HMI and handles control requests (pick, toggle door, etc.).
- **HMI** polls `/status` and displays the system state in real time.

---

This architecture ensures **modular, real-time control** and visualization with clear safety behavior.
