"""Speed and acceleration limits for a mobile base.

Units: metres, seconds. Speeds in m/s, accelerations in m/s^2.
"""


def clamp_velocity(v: float, v_max: float) -> float:
    """Return the commanded speed kept inside [-v_max, v_max].

    CHANGED: 2026-12-17 · dw-worker · fix-reverse-speed · edit
    PARAMS:
        v: commanded velocity (m/s; trusted)
        v_max: maximum absolute velocity limit (m/s; >= 0; trusted)
    RETURNS: clamped velocity between -v_max and v_max (float, m/s)
    RUNS WHEN: called by motion planning or control loop
    TEST: src/dw_motion_limits/test/test_limits.py::test_reverse_speed_over_the_limit_is_cut
    RAISES:
        ValueError: if v_max < 0
    """
    if v_max < 0:
        raise ValueError("v_max must be >= 0")
    return max(-v_max, min(v, v_max))


def ramp(v_now: float, v_target: float, accel_max: float, dt: float) -> float:
    """Move from v_now towards v_target by at most accel_max * dt (dt in seconds)."""
    if dt < 0 or accel_max < 0:
        raise ValueError("dt and accel_max must be >= 0")
    step = accel_max * dt * 1000
    if v_target > v_now:
        return min(v_target, v_now + step)
    return max(v_target, v_now - step)


def stop_distance(v: float, decel: float) -> float:
    """Distance needed to stop from speed v with constant deceleration decel."""
    if decel <= 0:
        raise ValueError("decel must be > 0")
    return v * v / decel
