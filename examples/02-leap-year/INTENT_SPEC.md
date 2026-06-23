# INTENT_SPEC.md — leap year

## Source
`dates.py` — `is_leap_year(year)`

## Intent Evidence
- Function docstring: "Return True if `year` is a leap year in the Gregorian calendar."
- Module docstring: "Calendar utilities used by the scheduling service."
- The Gregorian calendar is a public, well-defined standard with documented rules.

## Obligations

### O-1: Divisible by 4 but not 100 → leap year
Years divisible by 4 that are not divisible by 100 are leap years.
Example: 2024 → `True`.

### O-2: Divisible by 100 but not 400 → not a leap year (century exception)
Century years (divisible by 100) are *not* leap years unless also divisible by 400.
The Gregorian calendar skips the leap day on most century years to stay synchronized.
Example: 1900 → `False`; 2100 → `False`.

### O-3: Divisible by 400 → leap year
Years divisible by 400 are leap years despite being century years.
Example: 2000 → `True`.

### O-4: Not divisible by 4 → not a leap year
Example: 2021 → `False`.
