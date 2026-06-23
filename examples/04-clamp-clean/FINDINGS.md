# FINDINGS.md — clamp

## Summary
No defects found in the behavior space examined.

## Analysis

Each obligation was checked by executing the code on a concrete input.

| Obligation | Input | Expected | Observed | Result |
|---|---|---|---|---|
| O-1: within range | `clamp(5, 0, 10)` | `5` | `5` | pass |
| O-2: below range | `clamp(-3, 0, 10)` | `0` | `0` | pass |
| O-3: above range | `clamp(20, 0, 10)` | `10` | `10` | pass |
| O-4: lower boundary | `clamp(0, 0, 10)` | `0` | `0` | pass |
| O-4: upper boundary | `clamp(10, 0, 10)` | `10` | `10` | pass |
| O-5: invalid range | `clamp(5, 10, 0)` | `ValueError` | `ValueError("low must not exceed high")` | pass |
| O-6: degenerate range | `clamp(5, 5, 5)` | `5` | `5` | pass |

The implementation correctly handles every case: in-range values pass through, out-of-range
values are replaced by the nearest bound, the boundaries are inclusive, an inverted range
raises a clear error, and the degenerate single-point range works correctly.

## Coverage gaps (not defects)
The test suite does not cover:
- The invalid-range case (`clamp(5, 10, 0)`) — a test for this would improve confidence.
- The degenerate single-point range (`clamp(5, 5, 5)`).

These are coverage observations, not behavioral findings. The implementation handles both cases
correctly when executed.
