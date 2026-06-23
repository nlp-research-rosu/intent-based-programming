# Finding Quality

A finding is a claim that something is wrong. A low-quality finding wastes a reviewer's time; a suppressed real bug causes harm. This file defines the bar a finding must clear to be reported, and the honesty rules that govern both promoting and dropping candidates.

---

## 1. Expected From Intent; Observed From Execution

Every finding has two sides:

- **Expected** — what intent says the code should do (derived from intent evidence, never from hand-modeling).
- **Observed** — what the code actually does on the concrete input, established by running the code.

Never assert the observed value by hand-modeling a language primitive. Division, modulo, integer widths, floating-point rounding, and implicit coercions are all traps for human reasoning.

**Illustration — the canonical failure.** A reviewer notices a `mean` function and reasons that `mean([1, 2])` returns `1`. Without executing, this reasoning feels plausible — perhaps the reviewer is thinking in language-specific terms. Running the code shows it actually returns `1.5`. The "finding" dies. Had the finding been reported without execution, it would have been wrong and would have wasted the reader's time. The rule is absolute: derive the expected value from intent, get the observed value by executing the real code, never hand-compute the result — even when your reasoning feels language-aware.

---

## 2. No Execution → No Finding

If a suspicion is input-reducible — that is, it can be tested by running the code on a concrete input — it must be confirmed by execution before it may be called a finding.

An unconfirmed suspicion is an **unconfirmed concern**. It may be noted in passing, but it must not appear in the headline, in the severity summary, or as a numbered finding.

**Structural and absence findings are allowed** without execution when they rest on a precise reading argument: for example, "this function has no check for the `owner` field before mutating the record." This is an observation about what is present in the source text, not a claim about runtime behavior. Label such findings explicitly as structure-based.

---

## 3. True-Positive Bar

A finding must be a genuine defect, not a restatement of the spec or a nitpick. It must meet all of:

1. There is a concrete input (or a precisely described structural absence) that demonstrates the problem.
2. The behavior on that input diverges from intent.
3. The divergence causes harm — a wrong answer, a missing check, a violated invariant — not just aesthetic displeasure.

A finding that merely restates "the function should do X" without identifying where the implementation fails to do X is not a finding.

---

## 4. Out-of-Domain Inputs — Refined

A cleanly-rejected out-of-domain input is not a bug. If the spec says "n must be positive" and the code raises a clear error on `n = -1`, that is correct behavior.

However, **silently mishandling** an out-of-domain input is a **missing-precondition finding**. Silent mishandling means: the function accepts the input, computes something, and returns a wrong or dangerous result without any error.

**Illustration.** A `withdraw(account, amount)` function is intended to debit an account. The spec does not say what happens when `amount` is negative. Calling `withdraw(account, -50)` silently adds 50 to the balance. This is not "out of scope" — it is a missing precondition: the function should reject negative amounts but does not. The finding is: "No guard on negative `amount`; `withdraw(account, -50)` credits the balance instead of rejecting." Report it.

---

## 5. Test Gaps Are Not Defects

The absence of a test for a behavior is not evidence that the behavior is wrong. It is evidence that the behavior is untested. Do not report "there is no test for X" as a defect in the implementation. A missing test may be worth noting as a coverage gap, but it is a distinct observation from a behavioral finding.

---

## 6. Honest Clean Results — Never Manufacture

If the analysis finds nothing wrong, say so. A clean result is valuable. Do not manufacture findings to appear thorough, and do not inflate the severity of weak signals to produce a more dramatic report.

The honest report of "no defects found in the behavior space examined" is preferable to a padded list of non-issues.

---

## 7. Adversarial Self-Check — Both Directions

Before finalizing, apply pressure in both directions:

**Drop direction:** For each unconfirmed suspicion, ask: "Did I actually run this, or am I hand-modeling?" If you did not run it, it must be demoted to unconfirmed concern or dropped.

**Keep direction:** For each candidate finding you are tempted to dismiss, ask: "Am I rationalizing this away?" Phrases like "probably intended," "out of scope," or "edge case the spec doesn't cover" are smells. If you can name a concrete divergence between intent and behavior, investigate it rather than dismissing it. Saying something is "out of scope" when there is a named, testable discrepancy is not an honest conclusion — it is avoidance.

---

## 8. Inferred-Assumption Intent → Downgrade

A finding whose expected value comes from an `inferred-assumption` obligation (see `intent-evidence.md` §3) is weaker than one supported by public docs or a docstring. Do not promote it to the same status as evidence-backed findings.

Downgrade: label it "possible intent mismatch — confirm" and either ask the code owner to verify the assumption before reporting, or present it clearly as conditional on the assumed intent being correct.

---

## 9. Summary

| Rule | Requirement |
|------|-------------|
| Expected value | From intent evidence — never hand-modeled |
| Observed value | From running the code — no exceptions |
| No execution | Demote to unconfirmed concern |
| Structural finding | Allowed; must be labeled structure-based |
| True-positive bar | Concrete repro + divergence from intent + real harm |
| Out-of-domain clean reject | Not a bug |
| Out-of-domain silent mishandling | Missing-precondition finding |
| Test gaps | Not defects |
| Clean result | Report honestly; do not manufacture |
| Self-check keep direction | Named divergence → investigate, do not rationalize away |
| Inferred-assumption intent | Downgrade to "possible intent mismatch — confirm" |
