# Security Lens

Used by `/find-bugs` when security review is requested. Apply every item on the checklist to the code under review, then rate each finding using the P1–P5 rubric before reporting.

---

## 1. Security-Property Checklist

Work through each category. Not every category will apply to every codebase — skip with a note when there is genuinely nothing to examine, but do not skip silently.

### 1.1 Authorization and Privilege
Does the code check that the caller has permission before acting? Are privilege levels enforced consistently, or does any path bypass the check? Look for direct object references, missing role checks, and operations that assume the caller is trusted.

### 1.2 Authentication and Session Integrity
Are session tokens validated before use? Is identity assumed rather than checked? Look for token reuse across sessions, missing expiry checks, and places where a user attribute (e.g., a user-id in a request body) is trusted without verification against the session.

### 1.3 Ownership and Tenant Isolation
In multi-tenant systems, does every data access verify that the record belongs to the requesting tenant or user? A query filtered only by `id` and not by `owner_id` or equivalent is a candidate isolation break.

### 1.4 Input Validation, Parsing, and Canonicalization
Are inputs validated before use? Look for: missing length or range checks; path traversal via `..`; SQL or command injection via unsanitized concatenation; Unicode normalization gaps (e.g., two representations of the same filename that bypass a denylist); and type coercions that silently widen or truncate.

### 1.5 State Transitions and Lifecycle
Are objects allowed to transition into states they should not reach? For example, can a cancelled order be fulfilled? Can a deleted account still authenticate? Draw the intended state machine from the spec and check whether the code enforces it.

### 1.6 Asset Movement, Balances, and Accounting
Any operation that moves money, credits, tokens, or inventory must be checked for: missing precondition guards (negative amounts, zero amounts); double-spend opportunities; failure paths that debit without crediting or vice versa; and integer overflow on accumulation.

### 1.7 External Calls, Callbacks, and Deserialization
Does the code make outbound requests using caller-supplied URLs or hosts (server-side request forgery)? Does it deserialize data from untrusted sources without validation? Does it process callbacks (webhooks, redirects) without verifying the source?

### 1.8 Replay, Ordering, and Idempotency
Can a valid request be replayed to produce a repeated effect? Are operations assumed to arrive in order when they may not? Nonces, timestamps, and idempotency keys should be checked for presence and enforcement.

### 1.9 Error Paths and Default Permissions
What happens when an error occurs mid-operation? Does the error path leave the system in an inconsistent state, or grant access rather than deny it? A default of "allow on error" is a security defect. Check that partial writes are rolled back and that permission checks that throw an exception do not silently pass.

### 1.10 Destructive and Administrative Operations
Are destructive operations (delete, purge, revoke, disable) gated behind appropriate confirmation, rate-limiting, or privilege checks? Is there a recovery path, and is it also protected? Administrative endpoints should be enumerated and their access controls verified independently.

---

## 2. Severity Rubric — P1 through P5

Every finding must cite which rubric level it applies and why. Do not inflate severity for speculative issues; apply the level that matches the realistic, demonstrable impact.

### P1 — Critical
**Impact:** Catastrophic and immediate. An attacker can compromise the system, steal significant assets, or cause irreversible harm without requiring any special access.  
**Exploitability:** Reachable by any unauthenticated caller or any authenticated user, with a straightforward exploit path.  
**Examples:** Remote code execution via unsanitized input; a `withdraw` endpoint that accepts negative amounts and credits the attacker's balance; an authentication bypass that lets any request claim any identity.

### P2 — High
**Impact:** Serious harm to one or more users or significant data exposure, but not full system compromise.  
**Exploitability:** Reachable by a low-privilege authenticated user; the exploit path is clear but may require knowing a target's identifier.  
**Examples:** An ownership check that is missing from one endpoint, allowing a user to read or modify another user's records; a session token that never expires, enabling persistent account takeover after a logout.

### P3 — Medium
**Impact:** Limited harm or disclosure; often requires specific conditions, a particular role, or attacker-controlled state.  
**Exploitability:** Reachable but conditional; the path works only in certain configurations or requires multiple steps.  
**Examples:** A rate-limit bypass that requires knowing the API structure; a state-transition gap that allows skipping a step only after a concurrent request; a log-injection that could mislead a human reviewer.

### P4 — Low
**Impact:** Minimal direct harm; often a defense-in-depth gap or a hardening issue rather than an exploitable defect.  
**Exploitability:** Difficult to exploit in isolation; impact is meaningful mainly if combined with other weaknesses.  
**Examples:** Verbose error messages that expose internal paths or stack traces; missing `HttpOnly` on a non-sensitive cookie; a default that is permissive but not directly exploitable given other controls.

### P5 — Informational
**Impact:** No direct security impact; the observation is about clarity, convention, or design hygiene.  
**Exploitability:** Not exploitable.  
**Examples:** A comment that names an internal hostname; a deprecated algorithm used in a context where confidentiality is not required; a permission check that is correct but structured in a way that makes auditing harder.

---

## 3. Reporting Rules

- **Cite the rubric line.** Every security finding must state its P-level and a one-sentence justification that names the impact and exploitability anchor (e.g., "P2 — any authenticated user can reach this endpoint and read another user's records").
- **Do not inflate for speculative issues.** A theoretical attack that requires conditions not present in this codebase is at most P4, not P1. If you cannot construct a concrete exploit path, say so.
- **Structural findings are allowed.** "There is no ownership check on this query" is a valid observation without needing to construct a full proof-of-concept, but label it structure-based and assign severity based on realistic impact.
- **Apply the checklist completely.** Every section of the checklist must be addressed. A section with no findings gets a one-line note: "No issues found in [category]."
