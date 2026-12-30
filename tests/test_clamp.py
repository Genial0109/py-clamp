import pytest

from clamp import clamp, scale


def test_clamp_inside_and_below():
    assert clamp(5, 0, 10) == 5
    assert clamp(-5, 0, 10) == 0


def test_scale():
    assert scale(2, 3) == 6


def test_bad_range():
    with pytest.raises(ValueError):
        clamp(1, 5, 0)


def test_clamp_above():
    assert clamp(15, 0, 10) == 10
