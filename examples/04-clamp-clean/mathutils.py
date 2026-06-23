"""Numeric utilities."""


def clamp(value, low, high):
    """Constrain `value` to the inclusive range [low, high].

    Requires low <= high. Returns `value` unchanged if it already lies within
    the range, otherwise the nearest bound.
    """
    if low > high:
        raise ValueError("low must not exceed high")
    if value < low:
        return low
    if value > high:
        return high
    return value
