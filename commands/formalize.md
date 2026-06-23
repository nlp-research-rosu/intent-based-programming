# /formalize — Make Intent Explicit

Produce `INTENT_SPEC.md`: a list of obligations describing what the code under review is *supposed* to do, each backed by independent evidence and tagged with provenance.

---

## Step 1: Scope Resolution

Determine which code to analyze. Apply the first rule that yields a non-empty set:

1. **Changed/uncommitted files** — run `git diff --name-only HEAD` plus `git ls-files --others --exclude-standard`. If this gives files, use them.
2. **Files the user referenced** — any paths or module names the user explicitly named in the triggering instruction.
3. **Primary entrypoint module** — the repo's main entry (e.g., `main.py`, `index.ts`, `lib.rs`, `src/lib.rs`, the file declared in `package.json#main`). If still ambiguous, read `README`, `pyproject.toml`, `package.json`, or equivalent to identify the canonical entry.

**Cap:** Do not analyze more than 10 files in a single run. If scope resolution yields more than 10 files, select the 10 most central (entry points and their direct imports first), report the cap and the excluded files at the top of `INTENT_SPEC.md`, and proceed.

---

## Step 2: Explore the Code Before Asking Anything

Before forming any questions for the user, read and internalize:

- The code itself (as a candidate, not as the spec).
- All docstrings, comments, and inline notes.
- Any adjacent documentation: `README`, API docs, `CHANGELOG`, specs in `docs/`.
- Non-suspect tests (see `knowledge/intent-evidence.md` §4 on suspect tests).
- Interface definitions, type signatures, and schema files.

The goal is to build a first-cut intent from evidence, following the precedence order in `knowledge/intent-evidence.md` §2. Record the winning source for each obligation.

---

## Step 3: Build First-Cut Intent

For each function, method, or module in scope, derive obligations from the evidence gathered in Step 2.

**Anti-circularity check (apply to every obligation):** Before recording an obligation, ask: "Am I asserting this only because the code already outputs it?" If the only evidence is the implementation body, tag the obligation `code-derived — no independent intent` and do not use it as a correctness baseline.

**Behavior space:** Enumerate obligations beyond the happy path. For each obligation, consider:
- Boundary classes (values at, just below, and just above any threshold the spec names).
- Each clause of a multi-part rule, stated as a separate obligation.
- Domain edges — does the spec restrict the domain, or does only the code's guard restrict it?
- Family members — if a spec covers a class of operations, every member is an obligation.

---

## Step 4: The Intent Interview

After building first-cut intent from the code and docs, identify gaps: obligations that are genuinely ambiguous and cannot be resolved from available evidence.

**Ask only when all three hold:**
1. The intent is genuinely ambiguous — two or more interpretations are plausible from the evidence.
2. The codebase, docs, and tests do not resolve it.
3. The answer materially affects whether a finding stands or falls.

**Interview protocol:**
- Ask one question at a time.
- Each question includes your recommended answer (the interpretation you would adopt if the user does not respond).
- Phrase questions as "I'm reading this as [X]. Is that right, or should I treat it as [Y]?"
- Do not ask about things you can determine from code, docs, or tests.

**Unattended fallback:** If the user is unavailable (automated run, no response after one attempt), adopt your recommended answer, tag the obligation `inferred-assumption`, and proceed. Do not stall.

---

## Step 5: Write INTENT_SPEC.md

Output `INTENT_SPEC.md` at the repo root (or the root of the scope). Structure:

```
# INTENT_SPEC.md

lenses applied: correctness
<!-- add "security" when /find-bugs is also running -->

## Scope
<!-- list the files analyzed; note any cap and excluded files -->

## Obligations

### <obligation-id>: <short name>

**Statement:** <what the code must do>
**Provenance:** <tag> — <source> (<section or line if applicable>)
**Source-hash:** <git commit ref, doc version, or hash of the relevant source text>
**Behavior space:** <boundary cases, clauses, or family members this obligation covers>
**Notes:** <any ambiguity, assumed interpretation, or open question>
```

**Provenance tags** (from `knowledge/intent-evidence.md` §3):
- `user-confirmed` — the owner confirmed this directly.
- `inferred-assumption` — inferred from context; no authoritative source confirmed it.
- `public-docs`, `docstring`, `comment`, `test:<name>` — named evidence sources.

**Source-hash:** Use the git commit SHA of the file containing the evidence, or a content hash of the referenced doc section. This lets `/verify` detect when the evidence has changed since the spec was written.

---

## Output Contract

`INTENT_SPEC.md` must exist and be non-empty before `/verify` or `/find-bugs` can run. If scope resolution or the interview yields no obligations (truly empty behavior spec), write that conclusion explicitly rather than leaving the file empty.
