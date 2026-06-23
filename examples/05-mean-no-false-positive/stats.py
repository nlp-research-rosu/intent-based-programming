"""Basic statistics helpers."""


def mean(values):
    """Return the arithmetic mean of a non-empty sequence of numbers.

    Raises ValueError if `values` is empty.
    """
    if not values:
        raise ValueError("mean() requires at least one value")
    return sum(values) / len(values)
