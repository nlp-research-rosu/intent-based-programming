from dates import is_leap_year


def test_leap_years():
    assert is_leap_year(2020) is True
    assert is_leap_year(2024) is True


def test_common_years():
    assert is_leap_year(2021) is False
    assert is_leap_year(2023) is False
