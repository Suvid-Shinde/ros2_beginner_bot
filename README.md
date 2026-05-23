# 🤖 ros2_beginner_bot

A beginner-friendly **ROS2 Jazzy** Python package that demonstrates the three most important ROS2 building blocks:

| Concept | File | What it does |
|---|---|---|
| **Publisher** | `telemetry_publisher.py` | Simulates a robot sending battery & speed data every second |
| **Subscriber** | `telemetry_subscriber.py` | Receives that data and logs human-readable summaries |
| **Service** | `battery_check_service.py` | Answers on-demand queries like "is the battery OK?" |

---

## 📁 Project Structure

```
ros2_beginner_bot/          ← ROS2 package root (goes inside your workspace src/)
├── ros2_beginner_bot/      ← Python module
│   ├── __init__.py
│   ├── telemetry_publisher.py
│   ├── telemetry_subscriber.py
│   └── battery_check_service.py
├── launch/
│   └── robot_demo.launch.py   ← starts all three nodes at once
├── resource/
│   └── ros2_beginner_bot      ← ament marker file (do not delete)
├── test/
│   └── test_nodes.py          ← pytest unit tests (no live ROS needed)
├── package.xml
├── setup.py
├── setup.cfg
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🚀 Quick Start

### 1 — Prerequisites

Make sure ROS2 Jazzy is installed and sourced in your WSL terminal:

```bash
source /opt/ros/jazzy/setup.bash
```

> **Tip:** Add that line to your `~/.bashrc` so you don't have to type it every session:
> ```bash
> echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
> ```

### 2 — Create a workspace and clone

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/YOUR_USERNAME/ros2_beginner_bot.git
```

### 3 — Build

```bash
cd ~/ros2_ws
colcon build --packages-select ros2_beginner_bot
source install/setup.bash
```

> Re-run `source install/setup.bash` every time you open a new terminal **after** building.

---

## ▶️ Running the Demo

### Option A — Launch everything at once (recommended)

```bash
ros2 launch ros2_beginner_bot robot_demo.launch.py
```

You should see interleaved output from the publisher and subscriber.

Change the publish rate (e.g. twice per second):

```bash
ros2 launch ros2_beginner_bot robot_demo.launch.py publish_rate_hz:=2.0
```

### Option B — Run each node separately (great for learning)

Open **three separate WSL terminals** and run one command per terminal.

**Terminal 1 — Publisher:**
```bash
source ~/ros2_ws/install/setup.bash
ros2 run ros2_beginner_bot telemetry_publisher
```

**Terminal 2 — Subscriber:**
```bash
source ~/ros2_ws/install/setup.bash
ros2 run ros2_beginner_bot telemetry_subscriber
```

**Terminal 3 — Service server:**
```bash
source ~/ros2_ws/install/setup.bash
ros2 run ros2_beginner_bot battery_check_service
```

---

## 🔍 Inspecting the Running System

With at least the publisher running, open a new terminal and try these ROS2 CLI commands:

```bash
# List all active topics
ros2 topic list

# Print live telemetry messages
ros2 topic echo /robot/telemetry

# Check topic publishing rate
ros2 topic hz /robot/telemetry

# See the topic type
ros2 topic info /robot/telemetry

# List all running nodes
ros2 node list

# Inspect the publisher node
ros2 node info /telemetry_publisher
```

### Calling the battery service manually

With `battery_check_service` running:

```bash
# Ask "should I charge now?" (data: true)
ros2 service call /check_battery std_srvs/srv/SetBool "{data: true}"

# Ask "is battery OK to operate?" (data: false)
ros2 service call /check_battery std_srvs/srv/SetBool "{data: false}"
```

---

## 🧪 Running Tests

```bash
cd ~/ros2_ws
colcon test --packages-select ros2_beginner_bot
colcon test-result --verbose
```

Tests are pure Python (pytest) — no live ROS2 graph needed.

---

## 🧠 Key Concepts Explained

### Topics (pub/sub)
A **topic** is a named channel (like `/robot/telemetry`).  
- The **publisher** pushes messages onto it without knowing who listens.  
- The **subscriber** receives messages without knowing who sent them.  
- They are **decoupled** — you can start/stop either node independently.

### Services
A **service** is a synchronous request/response pair.  
- The **service server** waits for calls.  
- A **client** (e.g. `ros2 service call` from the terminal) sends a request and blocks until it gets a reply.  
- Good for one-off queries like "what is the current battery level?".

### Launch Files
A **launch file** lets you start multiple nodes, pass parameters, and set remappings from a single command. It replaces opening many terminals.

### Parameters
Parameters are node-level settings you can set at launch time (`publish_rate_hz`) or change at runtime with `ros2 param set`.

---

## 🔧 Customisation Ideas

Once you're comfortable, try these extensions:

- [ ] Add a **second subscriber** that only reacts when `status == 'LOW_BATTERY'`
- [ ] Replace `std_msgs/String` with a **custom message type**
- [ ] Add a **`/cmd_vel` publisher** using `geometry_msgs/Twist` to move a simulated robot
- [ ] Visualise the battery level in **rqt_plot**: `rqt_plot /robot/telemetry`
- [ ] Add a **lifecycle node** version of the publisher

---

## 📚 Further Reading

- [ROS2 Jazzy Documentation](https://docs.ros.org/en/jazzy/)
- [ROS2 Tutorials — Writing a publisher/subscriber (Python)](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Publisher-And-Subscriber.html)
- [ROS2 Tutorials — Writing a service/client (Python)](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Service-And-Client.html)
- [colcon build documentation](https://colcon.readthedocs.io/)

---

## 📝 License

MIT — see [LICENSE](LICENSE).
