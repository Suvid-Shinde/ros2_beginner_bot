#!/usr/bin/env python3
"""
battery_check_service.py
------------------------
Beginner ROS2 Node #3 — Service Server

Exposes a '/check_battery' service (using SetBool from std_srvs).
  • Request:  bool data   →  True  = "charge now?",  False = "is battery OK?"
  • Response: bool success + string message

Key concepts demonstrated:
  - Creating a service server
  - Handling synchronous request/response
  - std_srvs/SetBool as a simple two-way interface
"""

import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool


# Shared "global" battery level so the service can reflect current state.
# In a real robot this would come from hardware feedback.
SIMULATED_BATTERY = 45.0   # percent


class BatteryCheckService(Node):
    """Answers synchronous queries about battery state."""

    def __init__(self):
        super().__init__('battery_check_service')

        self.srv = self.create_service(
            SetBool,
            '/check_battery',
            self.handle_request
        )
        self.get_logger().info(
            "BatteryCheckService ready — call '/check_battery' (SetBool)"
        )

    # ------------------------------------------------------------------ #
    #  Service callback                                                    #
    # ------------------------------------------------------------------ #
    def handle_request(self, request: SetBool.Request, response: SetBool.Response):
        battery = SIMULATED_BATTERY   # in a real node: read from a topic/sensor

        if request.data:
            # Caller is asking: "should I charge now?"
            response.success = battery < 30.0
            response.message = (
                f'Battery at {battery:.1f}% — '
                + ('YES, please charge!' if response.success else 'No need yet.')
            )
        else:
            # Caller is asking: "is the battery OK to operate?"
            response.success = battery >= 20.0
            response.message = (
                f'Battery at {battery:.1f}% — '
                + ('OK to operate.' if response.success else 'WARNING: too low!')
            )

        self.get_logger().info(
            f'Service called (data={request.data}) → {response.message}'
        )
        return response


# --------------------------------------------------------------------------- #
def main(args=None):
    rclpy.init(args=args)
    node = BatteryCheckService()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
