#!/usr/bin/env python3
"""
telemetry_subscriber.py
-----------------------
Beginner ROS2 Node #2 — Subscriber

Listens on '/robot/telemetry', parses the JSON payload, and logs
human-readable summaries.  Also tracks simple statistics (messages
received, minimum/maximum battery seen).

Key concepts demonstrated:
  - Subscribing to a topic
  - Parsing message data
  - Maintaining node state across callbacks
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import json


class TelemetrySubscriber(Node):
    """Receives and displays robot telemetry."""

    def __init__(self):
        super().__init__('telemetry_subscriber')

        # Subscribe to the same topic the publisher uses
        self.subscription = self.create_subscription(
            String,
            '/robot/telemetry',
            self.listener_callback,   # called every time a message arrives
            10                        # QoS queue depth
        )

        # Simple statistics tracked across messages
        self._count       = 0
        self._min_battery = 100.0
        self._max_speed   = 0.0

        self.get_logger().info('TelemetrySubscriber started — waiting for messages…')

    # ------------------------------------------------------------------ #
    #  Subscriber callback                                                 #
    # ------------------------------------------------------------------ #
    def listener_callback(self, msg: String):
        self._count += 1

        try:
            data = json.loads(msg.data)
        except json.JSONDecodeError:
            self.get_logger().warn(f'Could not parse message: {msg.data}')
            return

        battery = data.get('battery_pct', 0.0)
        speed   = data.get('speed_ms',   0.0)
        status  = data.get('status',     'UNKNOWN')
        tick    = data.get('tick',       '?')

        # Update running stats
        self._min_battery = min(self._min_battery, battery)
        self._max_speed   = max(self._max_speed,   speed)

        # Choose log level based on robot status
        log_fn = self.get_logger().warn if status != 'OK' else self.get_logger().info
        log_fn(
            f'[#{tick}] Battery: {battery:5.1f}%  '
            f'Speed: {speed:.3f} m/s  '
            f'Status: {status}'
        )

        # Print a stats summary every 10 messages
        if self._count % 10 == 0:
            self.get_logger().info(
                f'--- Stats after {self._count} messages | '
                f'Min battery: {self._min_battery:.1f}%  '
                f'Max speed: {self._max_speed:.3f} m/s ---'
            )


# --------------------------------------------------------------------------- #
def main(args=None):
    rclpy.init(args=args)
    node = TelemetrySubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.get_logger().info(
            f'Shutting down — received {node._count} messages total.'
        )
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
