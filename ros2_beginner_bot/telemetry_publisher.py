#!/usr/bin/env python3
"""
telemetry_publisher.py
----------------------
Beginner ROS2 Node #1 — Publisher

Simulates a robot publishing telemetry data (battery level, speed, status)
on the '/robot/telemetry' topic every second.

Key concepts demonstrated:
  - Creating a ROS2 node
  - Publishing to a topic (std_msgs/String)
  - Using a timer callback
  - rclpy spin lifecycle
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import json
import math


class TelemetryPublisher(Node):
    """Publishes simulated robot telemetry at a fixed rate."""

    def __init__(self):
        # Every node needs a unique name — this is how ROS2 identifies it
        super().__init__('telemetry_publisher')

        # Declare and read a parameter (overridable at launch time)
        self.declare_parameter('publish_rate_hz', 1.0)
        rate = self.get_parameter('publish_rate_hz').get_parameter_value().double_value

        # Create a publisher on topic '/robot/telemetry' with a queue size of 10
        self.publisher_ = self.create_publisher(String, '/robot/telemetry', 10)

        # Create a timer that fires at `rate` Hz
        period = 1.0 / rate
        self.timer = self.create_timer(period, self.timer_callback)

        self._tick = 0  # counts how many messages we've published
        self.get_logger().info(
            f'TelemetryPublisher started — publishing at {rate} Hz'
        )

    # ------------------------------------------------------------------ #
    #  Timer callback — called every `period` seconds                      #
    # ------------------------------------------------------------------ #
    def timer_callback(self):
        self._tick += 1

        # Simulate slowly draining battery and oscillating speed
        battery_pct = max(0.0, 100.0 - self._tick * 0.5)
        speed_ms    = round(abs(math.sin(self._tick * 0.2)) * 1.5, 3)
        status      = 'OK' if battery_pct > 20.0 else 'LOW_BATTERY'

        payload = {
            'tick'      : self._tick,
            'battery_pct': round(battery_pct, 1),
            'speed_ms'  : speed_ms,
            'status'    : status,
        }

        msg = String()
        msg.data = json.dumps(payload)
        self.publisher_.publish(msg)

        self.get_logger().info(f'Published → {msg.data}')


# --------------------------------------------------------------------------- #
def main(args=None):
    rclpy.init(args=args)          # initialise the ROS2 client library
    node = TelemetryPublisher()
    try:
        rclpy.spin(node)           # block until Ctrl-C
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
