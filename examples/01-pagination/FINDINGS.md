# FINDINGS.md — pagination

## Summary
1 defect found: `page_count` uses floor division and drops the partial last page.

## Findings

### F-1: Off-by-one on non-divisible totals (partial last page silently lost)

**Obligation:** O-1 / O-4 — all items must fit on returned pages; partial last page rounds up.

**Input:** `page_count(11, 5)`

**Expected (intent-derived):** `3`
Eleven items at 5-per-page requires 3 pages: pages 1–2 hold 5 items each, page 3 holds the
remaining 1 item. The docstring says "pages needed to display *all* items."

**Observed (executed):** `2`
Running `page_count(11, 5)` returns `2`. The eleventh item has no page.

**Confidence:** confirmed

**Repro:**
```python
from pagination import page_count
assert page_count(11, 5) == 3   # fails — returns 2
```

**Additional confirmed cases:**
- `page_count(1, 5)` → observed `0`, expected `1`
- `page_count(6, 5)` → observed `1`, expected `2`
- `page_count(9, 5)` → observed `1`, expected `2`

**Root cause:** `return total_items // per_page` uses floor division. When `total_items % per_page != 0`,
the remainder is discarded instead of opening one more page.

**Fix:** Replace floor division with ceiling division:
```python
import math
return math.ceil(total_items / per_page)
# or equivalently: return (total_items + per_page - 1) // per_page
```

---

## Coverage gap (not a defect)
The existing tests cover only exact multiples (`page_count(10, 5)`, `page_count(9, 3)`, `page_count(100, 10)`)
and zero. No test exercises a non-multiple input, so the bug passes the test suite.
Adding `assert page_count(11, 5) == 3` would catch it.
