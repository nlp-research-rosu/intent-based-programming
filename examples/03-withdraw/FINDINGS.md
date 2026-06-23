# FINDINGS.md — withdraw

## Summary
1 defect found: no guard on negative `amount`; a negative withdrawal silently credits the balance.

## Findings

### F-1: Missing precondition — negative amount silently credits the account

**Obligation:** O-3 — `amount` must be non-negative for a withdrawal to make sense.

**Input:** `withdraw(100, -50)`

**Expected (intent-derived):** reject with an error
The function is described as a withdrawal — a debit operation. Passing `-50` as the amount to
"withdraw" is not a meaningful withdrawal; the intent is to remove money. The function should
raise a `ValueError` (or similar) rather than silently add to the balance.

**Observed (executed):** `150`
Running `withdraw(100, -50)` returns `150`. The balance increases by 50 instead of decreasing.
The function computes `100 - (-50) = 150` and returns it with no error.

**Confidence:** confirmed

**Repro:**
```python
from account import withdraw
result = withdraw(100, -50)
print(result)   # prints 150 — account was credited, not debited
```

**Additional confirmed cases:**
- `withdraw(100, -1)` → observed `101` (silent credit of 1)
- `withdraw(0, -10)` → observed `10` (silent credit of 10 on a zero-balance account)

**Finding type:** missing-precondition (structure-based + execution-confirmed)
The guard `if amount > balance` does not cover the negative-amount case. A negative amount
always satisfies `amount <= balance`, so it passes straight through to `balance - amount`.

**Fix:** Add a non-negative guard before the existing overdraft check:
```python
def withdraw(balance, amount):
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount
```

---

## Note on the overdraft guard (O-2)
`withdraw(50, 60)` correctly raises `ValueError("insufficient funds")`. That guard works as intended.
