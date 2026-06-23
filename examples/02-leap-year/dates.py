"""Calendar utilities used by the scheduling service."""


def is_leap_year(year):
    """Return True if `year` is a leap year in the Gregorian calendar."""
    return year % 4 == 0
