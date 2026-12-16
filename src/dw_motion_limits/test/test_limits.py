import pytest

from dw_motion_limits.limits import clamp_velocity, ramp, stop_distance


def test_forward_speed_over_the_limit_is_cut():
    assert clamp_velocity(2.5, 1.0) == 1.0


def test_speed_inside_the_limit_is_kept():
    assert clamp_velocity(0.4, 1.0) == 0.4


def test_negative_limit_is_refused():
    with pytest.raises(ValueError):
        clamp_velocity(0.5, -1.0)


def test_ramp_at_target_stays():
    assert ramp(0.8, 0.8, 0.5, 0.1) == 0.8


def test_ramp_with_zero_time_does_not_move():
    assert ramp(0.0, 1.0, 0.5, 0.0) == 0.0


def test_stop_distance_from_rest_is_zero():
    assert stop_distance(0.0, 1.0) == 0.0


def test_stop_distance_needs_positive_decel():
    with pytest.raises(ValueError):
        stop_distance(1.0, 0.0)


def test_reverse_speed_over_the_limit_is_cut():
    assert clamp_velocity(-3.0, 1.0) == -1.0


def test_clamp_velocity_edges_and_types():
    assert clamp_velocity(0.0, 1.0) == 0.0
    assert clamp_velocity(-1.0, 1.0) == -1.0
    assert clamp_velocity(1.0, 1.0) == 1.0
    assert clamp_velocity(-0.5, 0.5) == -0.5
    assert clamp_velocity(5.0, 0.0) == 0.0
    assert clamp_velocity(-5.0, 0.0) == 0.0

