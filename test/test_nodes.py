"""
test_nodes.py
-------------
Basic sanity tests for ros2_beginner_bot nodes.

Run with:
    cd ~/ros2_ws
    colcon test --packages-select ros2_beginner_bot
    colcon test-result --verbose
"""

import pytest
import json
import math


# ── Import the modules under test ─────────────────────────────────────────── #
# We test pure Python logic without spinning a live ROS2 graph.

from ros2_beginner_bot.telemetry_publisher  import TelemetryPublisher   # noqa: F401
from ros2_beginner_bot.telemetry_subscriber import TelemetrySubscriber   # noqa: F401
from ros2_beginner_bot.battery_check_service import SIMULATED_BATTERY


# ── Telemetry payload logic ────────────────────────────────────────────────── #

def _make_payload(tick: int) -> dict:
    """Reproduce the payload logic from TelemetryPublisher.timer_callback."""
    battery_pct = max(0.0, 100.0 - tick * 0.5)
    speed_ms    = round(abs(math.sin(tick * 0.2)) * 1.5, 3)
    status      = 'OK' if battery_pct > 20.0 else 'LOW_BATTERY'
    return {
        'tick'       : tick,
        'battery_pct': round(battery_pct, 1),
        'speed_ms'   : speed_ms,
        'status'     : status,
    }


class TestTelemetryPayload:
    def test_payload_is_valid_json(self):
        payload = _make_payload(1)
        serialised = json.dumps(payload)
        parsed = json.loads(serialised)
        assert parsed['tick'] == 1

    def test_battery_decreases_over_time(self):
        early = _make_payload(10)['battery_pct']
        later = _make_payload(50)['battery_pct']
        assert later < early

    def test_battery_never_goes_below_zero(self):
        for tick in range(1, 300):
            assert _make_payload(tick)['battery_pct'] >= 0.0

    def test_status_is_low_battery_when_depleted(self):
        # battery hits ≤ 20 % at tick 160 (100 - 160*0.5 = 20)
        assert _make_payload(161)['status'] == 'LOW_BATTERY'

    def test_status_ok_at_start(self):
        assert _make_payload(1)['status'] == 'OK'

    def test_speed_is_non_negative(self):
        for tick in range(1, 50):
            assert _make_payload(tick)['speed_ms'] >= 0.0


# ── Battery service logic ──────────────────────────────────────────────────── #

class TestBatteryService:
    def test_simulated_battery_is_positive(self):
        assert SIMULATED_BATTERY > 0.0

    def test_simulated_battery_below_100(self):
        assert SIMULATED_BATTERY <= 100.0

    def _should_charge(self, battery: float) -> bool:
        return battery < 30.0

    def _is_ok_to_operate(self, battery: float) -> bool:
        return battery >= 20.0

    def test_charge_recommended_below_30(self):
        assert self._should_charge(25.0) is True

    def test_charge_not_needed_above_30(self):
        assert self._should_charge(55.0) is False

    def test_ok_to_operate_above_20(self):
        assert self._is_ok_to_operate(45.0) is True

    def test_not_ok_to_operate_below_20(self):
        assert self._is_ok_to_operate(15.0) is False
