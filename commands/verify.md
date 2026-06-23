# /verify — Check Code Against Intent

Check each obligation in `INTENT_SPEC.md` against the actual behavior of the code. Produce `FINDINGS.md`.

---

## Step 1: Resolve INTENT_SPEC.md

Before doing anything else, locate `INTENT_SPEC.md`.

**If absent:** Run `/formalize` first, then return here.

**Staleness check (apply per obligation):** An obligation is stale if its `source-hash` no longer matches the current content of the referenced source (file has changed since the spec was written). For each stale obligation:
- Re-derive the obligation from the current evidence using the rules in `knowledge/intent-evidence.md`.
- If the original obligation was `user-confirmed`, preserve it with a note that the source has changed and the confirmation may need revisiting — do not silently overwrite a human's confirmation.
- If re-derivation yields a different obligation, update it and note the change.

Proceed with fresh or re-derived obligations only.

---

## Step 2: Check Each Obligation

For each obligation in `INTENT_SPEC.md`, work through:

1. **Identify the expected value** — what intent says the code should do on the input(s) relevant to this obligation. Never hand-model language primitives; derive from the spec.

2. **Identify a concrete input** — a specific input that exercises the obligation (boundary case, representative value, or structural path).

3. **Execute the code** on that input to get the observed value. Do not assert the observed value by hand.
   - If the code cannot be executed in this environment (no runtime, missing dependencies, external calls), note this explicitly and apply structural analysis only (see §3).

4. **Compare expected vs. observed.** If they match, the obligation is satisfied. If they diverge, open a candidate finding.

5. **Apply the true-positive bar** (`knowledge/finding-quality.md` §3): the divergence must be a genuine defect with a concrete repro, not a restatement of the spec.

6. **Adversarial self-check** both directions (`knowledge/finding-quality.md` §7):
   - Drop direction: did I actually run this, or am I hand-modeling?
   - Keep direction: am I rationalizing away a real discrepancy?

---

## Step 3: Structural Findings

A structural observation — "this function has no guard for X" — is allowed without execution when it rests on a precise reading of the source text. Label such findings `structure-based`. Assign confidence accordingly (lower than execution-confirmed findings).

---

## Step 4: Downgrade Inferred-Assumption Findings

A finding whose expected value rests solely on an `inferred-assumption` obligation is weaker than one backed by public docs or a docstring. Downgrade it: label it "possible intent mismatch — confirm" and present it as conditional on the assumed intent being correct. Do not promote it to the same status as evidence-backed findings.

---

## Step 5: Test Recommendations

If gaps are found, recommend tests that would catch the defect. Rules:
- **Add or keep only.** Never recommend removing an existing test.
- **Never remove tests** as part of this analysis.
- A missing test is a coverage gap, not a defect — note it separately from behavioral findings.

---

## Step 6: Write FINDINGS.md

Output `FINDINGS.md` at the repo root (or alongside `INTENT_SPEC.md`). Structure:

```
# FINDINGS.md

## Summary
<!-- one-line verdict: N defect(s) found / no defects found in the behavior space examined -->

## Findings

### F-<n>: <short name>

**Obligation:** <obligation-id from INTENT_SPEC.md>
**Input:** <the concrete input used>
**Expected (intent-derived):** <what the spec says should happen>
**Observed (executed):** <what the code actually did>
**Confidence:** confirmed | structure-based | possible intent mismatch — confirm
**Repro:** <minimal code or command to reproduce>
**Fix:** <what needs to change>

---
```

**Clean result:** If no defects are found, write:

```
# FINDINGS.md

## Summary
No defects found in the behavior space examined.

## Analysis
<!-- list each obligation checked and its result -->
```

Do not manufacture findings. A clean result is valuable.

---

## Scope Note

`/verify` applies the correctness lens only. Security obligations added to `INTENT_SPEC.md` by `/find-bugs` (in the `## Security obligations` section) are visible here, but unmet security obligations are **not** treated as correctness defects by `/verify`. They belong to `SECURITY_FINDINGS.md`. Do not elevate them into `FINDINGS.md`.

Intent questions belong to `/formalize`. `/verify` never blocks on intent questions — use whatever is in `INTENT_SPEC.md`, re-derive stale obligations, and proceed.
