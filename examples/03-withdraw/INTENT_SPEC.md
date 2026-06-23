# INTENT_SPEC.md — withdraw

## Source
`account.py` — `withdraw(balance, amount)`

## Intent Evidence
- Module docstring: "Simple in-memory account balance operations for the wallet service."
- Function docstring: "Withdraw `amount` from `balance` and return the resulting balance."
- Docstring invariant: "A withdrawal must never overdraw the account."

## Obligations

### O-1: Normal withdrawal reduces balance correctly
`withdraw(balance, amount) == balance - amount` when `0 <= amount <= balance`.

### O-2: Overdraft rejected
`withdraw(balance, amount)` raises `ValueError` when `amount > balance`.
The implementation handles this correctly (guard: `if amount > balance: raise ValueError`).

### O-3: Withdrawal amount must be non-negative
A "withdrawal" is a debit operation — removing money from an account. The word "withdraw"
and the debit semantics (`balance - amount`) imply that `amount` must be a positive number
(or at minimum zero). Passing a negative `amount` does not describe a withdrawal; it would
silently credit the account.

The function should reject negative amounts. It currently does not.
