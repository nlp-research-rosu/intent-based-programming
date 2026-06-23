# FINDINGS.md — leap year

## Summary
1 defect found: `is_leap_year` omits the Gregorian century exception rule.

## Findings

### F-1: Century years incorrectly reported as leap years

**Obligation:** O-2 — years divisible by 100 but not 400 must return `False`.

**Input:** `is_leap_year(1900)`

**Expected (intent-derived):** `False`
The docstring specifies "the Gregorian calendar." Under the Gregorian calendar, 1900 is not a
leap year: it is divisible by 100 but not by 400, so the leap day is skipped.

**Observed (executed):** `True`
Running `is_leap_year(1900)` returns `True`. The function treats any multiple of 4 as a leap year.

**Confidence:** confirmed

**Repro:**
```python
from dates import is_leap_year
assert is_leap_year(1900) is False   # fails — returns True
```

**Additional confirmed cases:**
- `is_leap_year(2100)` → observed `True`, expected `False`
- `is_leap_year(1800)` → observed `True`, expected `False`
- `is_leap_year(2000)` → observed `True`, expected `True` (passes — 2000 is divisible by 400)

**Root cause:** `return year % 4 == 0` implements only the first rule of the Gregorian leap-year
algorithm. The century exception (`year % 100 == 0 → not leap`) and the 400-year override
(`year % 400 == 0 → leap`) are both missing.

**Fix:**
```python
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```

---

## Coverage gap (not a defect)
The existing tests use only 2020, 2024 (leap) and 2021, 2023 (non-leap) — all non-century years.
No test exercises century years, so the bug passes the test suite.
