# INTENT_SPEC.md — mean

## Source
`stats.py` — `mean(values)`

## Intent Evidence
- Function docstring: "Return the arithmetic mean of a non-empty sequence of numbers."
- Docstring contract: "Raises ValueError if `values` is empty."

## Obligations

### O-1: Arithmetic mean of a non-empty list
`mean(values) == sum(values) / len(values)` for any non-empty list of numbers.

### O-2: Empty input raises ValueError
`mean([])` raises `ValueError`.

### O-3: Single-element list returns that element
`mean([x]) == x` for any numeric `x`.
