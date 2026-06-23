# Intent-Based Programming (IBP)

**Find the silent bugs your tests pass and your reviews miss.**

---

## What it is

IBP is a provider-neutral agent skill — works with Claude Code, Codex, or any agent that reads a skill directory. You point it at code, and the agent derives what that code *should* do from independent evidence (documentation, contracts, tests, comments), then checks whether the code actually does it. Discrepancies come back as plain-language findings with the evidence that supports them.

Nothing to install beyond the skill itself. No external prover, no service, no account.

IBP shows you where your code diverges from its intended behavior. It does **not** prove your code correct for all inputs.

---

## Install

```bash
python3 scripts/install_skill.py --dest claude    # Claude Code
python3 scripts/install_skill.py --dest codex     # Codex
```

---

## First run

Tell your agent:

> "Use IBP on this code."

The agent takes it from there — you do not need to call any commands manually.

---

## What you get back

- **`INTENT_SPEC.md`** — the derived intent: what each function is supposed to do, with evidence sources.
- **`FINDINGS.md`** — where the code diverges from that intent.
- **`SECURITY_FINDINGS.md`** — security-relevant findings, when applicable.

---

## How it avoids circular analysis

IBP derives intent *before* reading the implementation. Evidence is ranked by independence: public API docs and specifications outrank docstrings, which outrank comments, which outrank tests. Tests written to match the current implementation (rather than to specify behavior) are excluded from intent derivation. This prevents the code from certifying itself.

---

## License

MIT
