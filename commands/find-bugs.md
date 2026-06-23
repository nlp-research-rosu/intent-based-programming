# /find-bugs — Security Lens

Apply the security checklist from `knowledge/security-lens.md` to the code in scope. Augment `INTENT_SPEC.md` with security obligations and produce `SECURITY_FINDINGS.md`.

---

## Step 1: Resolve INTENT_SPEC.md

**If absent:** Run `/formalize` first, then return here. `/find-bugs` needs the scope and the base obligations.

**Staleness check:** Apply the same staleness rule as `/verify` — re-derive obligations whose source-hash no longer matches. Preserve `user-confirmed` obligations with a staleness note.

---

## Step 2: Augment INTENT_SPEC.md — Security Obligations

Add a dedicated section to `INTENT_SPEC.md`:

```
## Security obligations

<!-- Only /find-bugs writes this section. /verify reads it but does NOT
     treat unmet security obligations as correctness defects. -->

### S-<n>: <short name>

**Category:** <checklist section, e.g., "1.1 Authorization and Privilege">
**Statement:** <what security property must hold>
**Provenance:** <tag> — <source>
**Source-hash:** <ref>
```

Write one obligation per distinct security property that applies to the code in scope. Do not duplicate base obligations already in `INTENT_SPEC.md`; add only security-specific ones.

---

## Step 3: Apply the Security Checklist

Work through every section of `knowledge/security-lens.md §1`. For each section:

- Examine the code in scope for the property described.
- If the section does not apply to this codebase, write a one-line note: "No issues found in [category name]." Do not skip silently.
- If a potential issue is found, build a finding (Step 4).

**Sections to cover:**
1. Authorization and Privilege
2. Authentication and Session Integrity
3. Ownership and Tenant Isolation
4. Input Validation, Parsing, and Canonicalization
5. State Transitions and Lifecycle
6. Asset Movement, Balances, and Accounting
7. External Calls, Callbacks, and Deserialization
8. Replay, Ordering, and Idempotency
9. Error Paths and Default Permissions
10. Destructive and Administrative Operations

---

## Step 4: Build Each Finding

For each candidate security finding:

1. **Assign severity** using the P1–P5 rubric in `knowledge/security-lens.md §2`. Apply the level that matches the realistic, demonstrable impact — do not inflate for speculative issues.

2. **Cite the rubric line.** Every finding must state its P-level and a one-sentence justification naming the impact and exploitability anchor (e.g., "P2 — any authenticated user can reach this endpoint and read another user's records").

3. **Provide a witnessing test when execution is feasible.** If the code can be run in this environment, provide a minimal test that demonstrates the issue.

4. **When execution is not feasible** (no runtime, external dependencies, infrastructure required), provide a labeled failing-scenario trace: a precise, step-by-step description of the attack path naming the inputs, the code path taken, and the outcome. Never fabricate execution results — label the trace clearly as a scenario, not a confirmed run.

5. **Structural findings are allowed** for absence-of-check observations ("there is no ownership check on this query"). Label them `structure-based` and assign severity based on realistic impact.

---

## Step 5: Rank and Write SECURITY_FINDINGS.md

Order findings P1 first, P5 last. Within a priority level, order by specificity (most concrete exploit path first).

```
# SECURITY_FINDINGS.md

## Summary
<!-- e.g., "2 findings: 1 P2, 1 P4. No issues found in 6 of 10 checklist sections." -->

## Findings

### SF-<n>: <short name>

**Severity:** P<n> — <one-sentence justification>
**Checklist section:** <e.g., "1.3 Ownership and Tenant Isolation">
**Security obligation:** S-<n> (from INTENT_SPEC.md § Security obligations)
**Description:** <what is wrong>
**Attack path / Scenario:** <concrete input or step-by-step trace; label "executed" or "scenario">
**Witnessing test:** <minimal test code, or "not executable in this environment — see scenario above">
**Fix:** <what needs to change>

---

## Checklist Coverage

| Section | Result |
|---------|--------|
| 1.1 Authorization and Privilege | <finding or "No issues found"> |
| 1.2 Authentication and Session Integrity | ... |
| 1.3 Ownership and Tenant Isolation | ... |
| 1.4 Input Validation, Parsing, Canonicalization | ... |
| 1.5 State Transitions and Lifecycle | ... |
| 1.6 Asset Movement, Balances, Accounting | ... |
| 1.7 External Calls, Callbacks, Deserialization | ... |
| 1.8 Replay, Ordering, Idempotency | ... |
| 1.9 Error Paths and Default Permissions | ... |
| 1.10 Destructive and Administrative Operations | ... |
```

**Clean result:** If no security issues are found, write that conclusion explicitly. Do not manufacture findings.

---

## Scope Note

Security obligations written by `/find-bugs` into `INTENT_SPEC.md ## Security obligations` are **only written by `/find-bugs`**. `/verify` reads the section but does not treat unmet security obligations as correctness defects and does not add to or modify the section.
