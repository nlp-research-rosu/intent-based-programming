# Intent-Based Programming (IBP) — Agent Entry

## What This Repo Does

IBP is an intent-driven bug-finder. Given a body of code, it derives what the code *should* do from independent evidence (docs, contracts, tests), then checks whether the code actually does it. The agent owns the full workflow — the user issues one instruction and the agent runs the appropriate commands without asking for step-by-step guidance.

## Triggers

Activate this skill when the user says any of:

- "use IBP on this code"
- "IBP my code"
- "find bugs in this"
- "find security bugs in this"

Also activate when the user asks for a code review with an intent or correctness angle, or when they ask whether some code "does what it's supposed to."

## Driving Model

**One instruction → agent-driven workflow.** The user never has to know or call the individual commands. The agent:

1. Runs `/formalize` to make intent explicit and produce `INTENT_SPEC.md`.
2. Runs `/verify` to check the code against that intent and produce `FINDINGS.md`.
3. If the trigger mentions security, or if `/formalize` surfaces security-relevant obligations, also runs `/find-bugs` to produce `SECURITY_FINDINGS.md`.

**When to ask the user a question.** Asking focused intent questions is expected and valuable — but only when all three conditions hold:

- The intent point is genuinely ambiguous (no clear answer from code, docs, tests, or comments).
- It cannot be resolved by exploring the codebase further.
- The answer materially affects whether a finding stands or falls.

Ask one question at a time, with a recommended answer. If the user is unavailable (unattended run), tag the unresolved obligation `inferred-assumption` and proceed.

**The agent infers; it does not stall.** When intent can be read from the evidence, record it with provenance and move on. Paralysis or excessive clarification requests are failures of the method.

## Engine Summary

IBP builds a model of intent before reading the implementation body, preventing the analysis from becoming circular (the code cannot certify itself). Evidence is ranked: public API docs and specifications outrank docstrings, which outrank comments, which outrank non-suspect tests, which outrank the code itself. Suspect tests — those written to match the current implementation rather than to specify independent behavior — are excluded from intent derivation. For each obligation, the agent records the evidence source and a source-hash so staleness can be detected on re-runs. Execution is required to confirm behavioral findings; structural observations (a missing check, an absent guard) are allowed without execution but must be labeled. Clean results are reported honestly.

## Routing

| Purpose | File |
|---------|------|
| Make intent explicit | `commands/formalize.md` |
| Check correctness against intent | `commands/verify.md` |
| Apply security checklist | `commands/find-bugs.md` |
| How to build intent from evidence | `knowledge/intent-evidence.md` |
| Finding quality bar and honesty rules | `knowledge/finding-quality.md` |
| Security checklist and severity rubric | `knowledge/security-lens.md` |

## What IBP Does Not Do

- It never claims your code is proven or guaranteed correct for all inputs. `/verify` checks your code against its intended behavior and shows where they diverge — it does not prove the absence of defects.
- It does not remove tests. Test recommendations are add/keep only.
- It does not fabricate findings. A clean result is reported as a clean result.
