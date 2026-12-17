import pytest

from dw_motion_limits.limits import clamp_velocity, ramp, stop_distance


def test_forward_speed_over_the_limit_is_cut():
    """WHAT: Tests that a forward speed exceeding v_max is capped at v_max.
    WHY: SPEC-VEL-CLAMP
    """
    assert clamp_velocity(2.5, 1.0) == 1.0


def test_speed_inside_the_limit_is_kept():
    """WHAT: Tests that a speed strictly within [-v_max, v_max] is unchanged.
    WHY: SPEC-VEL-CLAMP
    """
    assert clamp_velocity(0.4, 1.0) == 0.4


def test_negative_limit_is_refused():
    """WHAT: Tests that a negative v_max raises ValueError.
    WHY: SPEC-VEL-CLAMP
    """
    with pytest.raises(ValueError):
        clamp_velocity(0.5, -1.0)


def test_reverse_speed_over_the_limit_is_cut():
    """WHAT: Tests that a reverse speed exceeding v_max in magnitude is capped at -v_max.
    WHY: SPEC-VEL-CLAMP
    """
    assert clamp_velocity(-3.0, 1.0) == -1.0


def test_zero_speed_and_zero_v_max():
    """WHAT: Tests clamping zero speed with zero v_max.
    WHY: SPEC-VEL-CLAMP
    """
    assert clamp_velocity(0.0, 0.0) == 0.0


def test_negative_speed_inside_limit():
    """WHAT: Tests negative speed within the limit range.
    WHY: SPEC-VEL-CLAMP
    """
    assert clamp_velocity(-0.5, 1.0) == -0.5


def test_ramp_at_target_stays():
    assert ramp(0.8, 0.8, 0.5, 0.1) == 0.8


def test_ramp_with_zero_time_does_not_move():
    assert ramp(0.0, 1.0, 0.5, 0.0) == 0.0


def test_stop_distance_from_rest_is_zero():
    assert stop_distance(0.0, 1.0) == 0.0


def test_stop_distance_needs_positive_decel():
    with pytest.raises(ValueError):
        stop_distance(1.0, 0.0)
