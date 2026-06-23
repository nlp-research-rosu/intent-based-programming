# NOTES.md — the no-false-positive lesson

This example teaches two patterns that produce false positives. Both are traps to avoid.

---

## Trap 1: Hand-modeling a primitive instead of executing

A reviewer looks at `mean([1, 2])` and reasons: "integer list, division might truncate, result
could be `1`." Without running the code, they file a finding: "`mean([1, 2])` returns `1` instead
of `1.5`."

Run it:

```python
from stats import mean
print(mean([1, 2]))   # 1.5
```

Observed: `1.5`. The "finding" is wrong. Python's `/` always performs float division; there is no
integer truncation. The reviewer was hand-modeling a language primitive — which the IBP discipline
forbids. The rule is absolute: derive expected from intent, get observed by running the code.
Never compute the result by hand, even when your reasoning feels language-aware.

This is the canonical example of a false positive from hand-modeling. It appears in
`knowledge/finding-quality.md` as the primary illustration.

---

## Trap 2: Reporting a TypeError on out-of-domain input as a defect

A reviewer calls `mean(["a", "b"])` and observes a `TypeError`. They file: "Bug: mean crashes
on string input."

This is not a finding. The docstring says the function takes "a non-empty sequence of numbers."
Strings are not numbers — they are outside the stated domain. A crash on out-of-domain input
is not a defect; it is correct behavior (the function does not claim to handle strings).

Per `knowledge/finding-quality.md` §4: a cleanly-rejected out-of-domain input is not a bug.
Only silent mishandling of an out-of-domain input (returning a wrong result with no error)
qualifies as a missing-precondition finding.

---

## Summary

Before filing any finding:
1. Run the code on the concrete input. Never hand-model primitives.
2. Check whether the input is in-domain. An error on an out-of-domain input is not a bug.
