# Intent Evidence

IBP analysis starts from intent, not from what the code happens to do. This file defines how to build intent, what counts as evidence, and how to enumerate the behavior space before looking at the implementation.

---

## 1. Build Intent Before Reading the Code (Anti-Circularity)

Every obligation you state must rest on evidence that is independent of the implementation body. If you can only say "the code does X, therefore X is correct," that is circular reasoning — you have made the code its own spec.

**Standing check:** Before recording an obligation, ask: *"Am I asserting this only because the code already outputs it?"* If yes, the obligation is `code-derived — no independent intent` and cannot certify correctness.

The code is a candidate implementation. It is what you are evaluating, not what you are evaluating against.

---

## 2. Evidence Precedence

When multiple sources describe behavior, prefer them in this order (highest first):

1. **Public contract** — published API docs, interface specification, standard (e.g., RFC, IEEE), or user-visible documentation.
2. **Docstring / function-level contract** — explicit statement of preconditions, postconditions, or behavior at the definition site.
3. **Comments** — inline notes, rationale, or examples in the source.
4. **Non-suspect tests** — automated tests that were not written after the fact to match broken behavior (see §4 on suspect tests).
5. **Code** — as a last resort, when nothing else is available, the code can inform intent and shape the model of intent — but only for properties not already challenged by a discrepancy, and never to certify the code correct (the anti-circularity standing check in §1 still binds).

Record the winning source in provenance. Example: `provenance: public-docs/accounting-spec-v2.md (section 4.2)`.

---

## 3. Provenance Tags

Every obligation carries a tag:

- `user-confirmed` — the human owner of this code confirmed the intent directly.
- `inferred-assumption` — you inferred this from context; no authoritative source confirmed it. Findings that rest only on inferred-assumption obligations are weaker and must be downgraded (see `finding-quality.md`).
- `<evidence-source>` — a named source: `public-docs`, `docstring`, `comment`, `test:test_name`.

Also record a **source-hash** (or commit ref / doc version) so that a later reader can detect when the underlying source has changed and the obligation may be stale.

---

## 4. Suspect Tests — Excluded From Intent Derivation

A test is **suspect** when it appears to have been written to pass the current implementation rather than to specify intent independently. Signs of suspect tests: they were added in the same commit that introduced the behavior under review; they mirror the code's structure too closely; or they would need to change to satisfy a credible external specification.

Suspect tests may not be used as intent evidence.

**Contrapositive trigger:** A test you would have to change in order to satisfy a credible external intent signal is a *positive bug signal*, not a reason to dismiss the discrepancy. The test cannot veto intent — but do not invert blindly. First confirm the external intent is genuinely authoritative.

---

## 5. Fix the Domain From Intent, Not From the Code's Guards

It is tempting to look at what the code accepts and conclude that is the domain. This is the *defined-out-of-existence* trap: a function that crashes on negative input is not therefore "specified only for non-negative input" unless the specification says so.

**Illustration.** Suppose a function `sum_to_n(n)` is documented as "returns the sum 1 + 2 + ... + n." A call `sum_to_n(-3)` may raise an exception or return 0 by accident. Neither behavior says the function is correct — it says the implementation did not handle a case that intent does not explicitly exclude. Check the specification: does it restrict n to positive integers? If not, the behavior on `sum_to_n(-3)` is underspecified, and the gap is worth noting.

Always ask: does the specification restrict the domain, or does only the code's guard restrict it?

---

## 6. Enumerate the Behavior Space From Intent

Do not let the code's branch structure dictate which behaviors you examine. Build the behavior space from intent:

- **Boundary classes** — values at, just below, and just above any threshold the spec names. A spec saying "at least one item" demands cases 0, 1, and 2.
- **Each clause of a multi-part rule** — if the spec states "items are sorted ascending, ties broken by insertion order," enumerate both the sort criterion and the tie-breaking criterion as separate obligations.
- **No-branch cases** — the simplest valid input, even when the code has no special case for it.
- **Family / table members** — when a spec covers a class of operations (e.g., arithmetic operators, HTTP verbs, status codes), every member is an obligation; you may not assume the others are correct because one was checked.
- **Joint contributors to one observable** — when a single visible result (e.g., a page count) is produced by multiple interacting parts (a count query, a division, a display formatter), each contributor is a separate obligation.

**Illustration.** A function is specified to "paginate results so every item appears on exactly one page." The behavior space is not just "does it show items?" It includes: does it floor-divide when intent says all items must appear? If `total_items = 10` and `page_size = 3`, the last page holds one item — `ceil(10/3) = 4` pages. A floor-divide implementation returns 3, silently dropping the last item. The spec's "every item" clause makes this an off-by-one violation, even if no test caught it.

---

## 7. Summary

| Step | Rule |
|------|------|
| Before reading code | Write obligations from evidence only |
| Anti-circularity check | "Is this obligation code-derived only?" → reject if yes |
| Evidence precedence | public-docs > docstring > comment > non-suspect tests > code |
| Provenance | tag + source-hash on every obligation |
| Suspect tests | exclude from intent; contrapositive: must-change test = bug signal |
| Domain | from spec, not from guards |
| Behavior space | all boundary classes, all spec clauses, all family members |
