# `/hunt-bugs` — use FVK to find and rank security bugs

Use the Formal Verification Kit to find security-impacting bugs in a target repository. This command runs the normal FVK workflow: intent-first formalization, K reachability claims, proof construction, and the full evidence package. The output is ranked findings, not a patch.

---

## Inputs

Require or infer these before starting:

- **Repository/path:** the target repo or path to analyze.
- **Scope within repo:** files, packages, features, or `whole repo`.
- **Repo name:** derive from the target repository directory name unless the user provides an explicit name.
- **Security-critical assets/roles:** known roles, privileges, assets, funds, tenants, sessions, or `none provided`.

Use:

- `.scratch/<repo-name>/` for working notes, intermediate analysis, temporary K drafts, and proof-construction scratch files.
- `.findings/<repo-name>/` for final finding reports and the final FVK evidence package.

---

## Scope rules

- Treat the current implementation as a candidate, not as the specification.
- Build public intent first from the prompt, docs, public tests, API names, comments, and default domain/security expectations.
- Do not use hidden tests, evaluator verdicts, benchmark status, gold patches, or private assumptions.
- Public tests are evidence, not an oracle. If a public test encodes behavior that conflicts with stated security intent, mark it `SUSPECT`.
- Do not patch production code unless the user explicitly asks for a repair pass.

---

## Required FVK workflow

1. Run the FVK bootstrap/reference workflow needed for the target.
2. Run `/formalize` for the requested scope, with security-relevant properties included in the formal spec.
3. Run `/verify` to construct the proof package.
4. Use proof obstacles, failed claims, unresolved claims, and intent/spec mismatches to identify security bugs.
5. Write all final artifacts and ranked findings under `.findings/<repo-name>/`.
6. Keep intermediate work under `.scratch/<repo-name>/`.
7. **Run the Final deep business-logic review (mandatory for every P0–P3 finding)** — see the dedicated section below. This is a required closing step, not optional.

A valid run must include the normal FVK artifact set:

- `INTENT_SPEC.md`
- `PUBLIC_EVIDENCE_LEDGER.md`
- `SPEC.md`
- `FORMAL_SPEC_ENGLISH.md`
- `SPEC_AUDIT.md`
- `PUBLIC_COMPATIBILITY_AUDIT.md`
- `FINDINGS.md`
- `PROOF.md`
- `mini-<lang>.k`
- `<program>-spec.k`

If credible K semantics or K claims cannot be written, mark the run `invalid/unresolved`. Do not degrade into Markdown-only review.

---

## Security formalization requirements

Write credible K semantics for the relevant language fragment, or use the project's existing semantics if available.

Write K reachability claims for security-relevant obligations when applicable:

- authorization and privilege boundaries;
- authentication and session invariants;
- ownership and tenant isolation;
- input validation, parsing, canonicalization, and normalization;
- state transitions and lifecycle rules;
- asset movement, balances, accounting, and financial effects;
- external calls, callbacks, webhooks, redirects, and deserialization;
- replay, ordering, idempotency, and race-sensitive behavior;
- error paths, fallbacks, and default permissions;
- destructive, administrative, or irreversible operations.

Every nontrivial claim must trace back to public intent evidence.

---

## Proof requirements

- Construct the proof against the K claims.
- If machine checking is not performed, label commands and results as `constructed, not machine-checked`.
- Include exact `kompile`, `kast`, and `kprove` commands in `PROOF.md`.
- Treat proof failures, missing invariants, and unprovable obligations as potential bug signals only when they correspond to public intent or security properties.

---

## Severity ranking

Rank each finding with this scale:

- **P1 Critical:** vulnerabilities that cause privilege escalation from unprivileged to admin, RCE, financial theft, or equivalent catastrophic impact.
- **P2 High:** vulnerabilities that affect the security of the software and impact the processes it supports.
- **P3 Medium:** vulnerabilities that affect multiple users and require little or no user interaction.
- **P4 Low:** vulnerabilities that affect singular users and require interaction or significant prerequisites.
- **P5 Informational:** non-exploitable issues, by-design behavior, acceptable business-risk findings, hardening notes, or unresolved proof gaps without demonstrated exploitability.

Do not inflate severity for speculative issues or proof gaps without exploitability.

---

## Finding format

For each finding in `.findings/<repo-name>/FINDINGS.md`, include:

- Title and P1-P5 severity.
- Public-intent evidence.
- Affected code paths.
- Security property violated.
- Related K claim(s).
- Whether the finding is proven, constructed-but-unchecked, or invalid/unresolved.
- Preconditions and attacker capabilities.
- Concrete exploit sketch or failing scenario.
- Impact.
- Minimal repair guidance.
- Targeted tests that would witness or guard the issue.

Prioritize findings where formal claims cannot be proven because the implementation violates public security intent. Do not report best-practice comments unless they map to an exploitable weakness or explicit public intent.

---

## Final deep business-logic review (mandatory for every P0–P3 finding)

After the artifacts and ranked findings exist, run a closing **deep business-logic / domain review** of every surviving P0/P1/P2/P3 finding. The earlier passes confirm the *mechanics* (the missing check, the unguarded sink); this pass pressure-tests the *domain*: does the finding still hold once the full protocol flow and cross-component dependencies are understood, and are there deeper domain-logic bugs nearby that a line-level pass misses?

For each repo with a P0–P3 finding:

1. **Map the domain** on a fresh clone: the business/economic model (what the system is *for*), the money/value/trust flow, the state machine, and the **cross-component / cross-contract / cross-program / cross-crate dependencies** (CPIs, external calls, libraries, on-chain collaborators, oracles, bridges, consensus peers). Fetch the key dependencies when they are needed to follow a flow end-to-end; if a dependency cannot be fetched, record it as a stated coverage gap.
2. **Reassess each existing P0–P3 finding in full business context** — does it hold once you understand the real flow and the guards in *collaborating* components? State the true domain impact (and adjust severity if the domain context strengthens or weakens it).
3. **Hunt adjacent domain-logic bugs** through domain lenses appropriate to the system, e.g.:
   - **accounting / value:** index/multiplier/interest application & staleness, rounding direction, conservation across wrap/mint/burn/transfer, credit↔debit symmetry, double-count, decimals/precision;
   - **cross-chain / messaging:** attestation/VAA/message replay & idempotency, recipient/payload binding actually enforced at the sink, rate-limit accounting, peer/emitter trust;
   - **consensus / ordering:** safety (no two conflicting commits) and liveness, term/vote/log invariants, authenticated-identity vs request-claimed-identity divergence;
   - **authority / config:** privilege & PDA/seed/`has_one` correctness, authority confusion between collaborating components, init/upgrade, pause;
   - **state machine / lifecycle:** dead-ends, skipped transitions, invariants that hold per-function but break across a multi-call sequence.
4. **Adversarially verify** every new candidate with the same reproduce-or-downgrade discipline (default refute; a P0–P4 not reproduced on real code → P5). Fold confirmed new findings into `FINDINGS.md` and the ranked output; record the deepened assessment of the existing findings.

This step is the default closing move of `/hunt-bugs`. Only skip it when there are zero P0–P3 findings (P4/P5-only runs).

Stop after producing the FVK artifacts, ranked findings, and the final deep business-logic review unless the user asks for a repair pass.
