"""
account.py — Holds the Account class that encapsulates all account state.

Design decisions:
- Transactions are stored as dicts with 'type', 'amount', and 'timestamp' keys.
- Balance starts at 0.0 by default but is configurable via constructor.
- The class exposes mutator methods (credit/debit) so operations.py never
  touches internal state directly.
"""

from datetime import datetime
from typing import List, Dict, Union


class Account:
    """Represents a single bank account with balance tracking and transaction history."""

    def __init__(self, initial_balance: float = 0.0) -> None:
        self._balance: float = initial_balance
        self._transactions: List[Dict[str, Union[str, float]]] = []

    # ── Properties ───────────────────────────────────────────────

    @property
    def balance(self) -> float:
        """Returns the current account balance."""
        return self._balance

    @property
    def transactions(self) -> List[Dict[str, Union[str, float]]]:
        """Returns a copy of the transaction history (prevents external mutation)."""
        return list(self._transactions)

    # ── Mutators ─────────────────────────────────────────────────

    def credit(self, amount: float) -> None:
        """Adds funds to the account and logs the transaction."""
        self._balance += amount
        self._transactions.append({
            "type": "Deposit",
            "amount": amount,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })

    def debit(self, amount: float) -> None:
        """Deducts funds from the account and logs the transaction."""
        self._balance -= amount
        self._transactions.append({
            "type": "Withdrawal",
            "amount": amount,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })
