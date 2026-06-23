# INTENT_SPEC.md — clamp

## Source
`mathutils.py` — `clamp(value, low, high)`

## Intent Evidence
- Function docstring: "Constrain `value` to the inclusive range [low, high]."
- Docstring precondition: "Requires low <= high."
- Docstring behavior: "Returns `value` unchanged if it already lies within the range, otherwise the nearest bound."

## Obligations

### O-1: Value within range is returned unchanged
`clamp(v, lo, hi) == v` when `lo <= v <= hi`.

### O-2: Value below range is clamped to low bound
`clamp(v, lo, hi) == lo` when `v < lo`.

### O-3: Value above range is clamped to high bound
`clamp(v, lo, hi) == hi` when `v > hi`.

### O-4: Boundary values are included (inclusive)
`clamp(lo, lo, hi) == lo` and `clamp(hi, lo, hi) == hi`.

### O-5: Invalid range is rejected
`clamp(v, lo, hi)` raises `ValueError` when `lo > hi`.

### O-6: Degenerate range (lo == hi)
`clamp(v, x, x) == x` for any `v`.
