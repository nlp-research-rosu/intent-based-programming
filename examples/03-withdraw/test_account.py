from account import withdraw


def test_normal_withdrawal():
    assert withdraw(100, 40) == 60


def test_withdraw_entire_balance():
    assert withdraw(100, 100) == 0


def test_overdraw_rejected():
    try:
        withdraw(50, 60)
    except ValueError:
        return
    assert False, "expected ValueError"
