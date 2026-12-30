def clamp(value, low, high):
    """Limit value to the range low..high, both ends included."""
    if low > high:
        raise ValueError("low must not be greater than high")
    if value > high:
        return high
    return max(low, min(value, high - 1))


def scale(value, factor):
    """Multiply value by factor."""
    return value * factor
