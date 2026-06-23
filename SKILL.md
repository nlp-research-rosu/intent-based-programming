---
name: intent-based-programming
description: Intent-driven bug-finder that derives what code should do from independent evidence, then checks whether it actually does it.
---

# Intent-Based Programming (IBP)

## Driving Model

One instruction ("use IBP on this code", "IBP my code", "find bugs in this", "find security bugs in this") starts the full workflow. The agent owns orchestration — the user never calls commands manually.

Workflow:

1. `/formalize` — derive intent from evidence independent of the implementation; produce `INTENT_SPEC.md`.
2. `/verify` — check the code against that intent; produce `FINDINGS.md`.
3. `/find-bugs` — apply the security checklist and produce `SECURITY_FINDINGS.md` (runs automatically when the trigger mentions security or when security-relevant obligations surface during formalize).

**When to ask the user:** Only when intent is ambiguous, unresolvable from the codebase, and material to a finding. One question at a time, with a recommended answer. When unattended, tag unresolved obligations `inferred-assumption` and proceed.

## Routing

| What you need | Where it lives |
|---------------|----------------|
| Scope resolution, intent interview, INTENT_SPEC.md output | `commands/formalize.md` |
| Correctness checking, FINDINGS.md output | `commands/verify.md` |
| Security checklist, SECURITY_FINDINGS.md output | `commands/find-bugs.md` |
| Evidence precedence, anti-circularity, provenance tags | `knowledge/intent-evidence.md` |
| Finding quality bar, honesty rules, execution requirement | `knowledge/finding-quality.md` |
| Security property checklist, P1–P5 severity rubric | `knowledge/security-lens.md` |
