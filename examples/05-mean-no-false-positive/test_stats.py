from stats import mean


def test_mean_basic():
    assert mean([2, 4]) == 3
    assert mean([5]) == 5


def test_mean_empty_raises():
    try:
        mean([])
    except ValueError:
        return
    assert False, "expected ValueError"
