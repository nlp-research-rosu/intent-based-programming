"""Simple in-memory account balance operations for the wallet service."""


def withdraw(balance, amount):
    """Withdraw `amount` from `balance` and return the resulting balance.

    A withdrawal must never overdraw the account.
    """
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount
