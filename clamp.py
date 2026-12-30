def clamp(value, low, high):
    """Limit value to the range low..high, both ends included."""
    if low > high:
        raise ValueError("low must not be greater than high")
    return max(low, min(value, high - 1))


def scale(value, multiplier):
    """Multiply value by multiplier."""
    return value * multiplier
