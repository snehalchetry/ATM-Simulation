"""
operations.py — Pure business-logic functions that act on an Account instance.

Each function receives the Account object, performs validation, and delegates
state mutations back to Account.credit() / Account.debit(). This keeps a clean
separation: Account owns data, operations.py owns rules.
"""

from atm.account import Account
from atm.utils import format_currency, get_valid_amount


def display_balance(account: Account) -> None:
    """Prints the account's current balance formatted as currency."""
    print(f"\n💰 Your current balance is: {format_currency(account.balance)}\n")


def deposit(account: Account) -> None:
    """Prompts for an amount, validates it, and credits the account."""
    amount = get_valid_amount("Enter deposit amount: ₹")

    # Bail out if input was non-numeric (already handled by get_valid_amount)
    if amount is None:
        return

    # Reject zero or negative deposits
    if amount <= 0:
        print("\n❌ Deposit amount must be greater than ₹0.00.\n")
        return

    account.credit(amount)
    print(f"\n✅ Successfully deposited {format_currency(amount)}.")
    print(f"   New balance: {format_currency(account.balance)}\n")


def withdraw(account: Account) -> None:
    """Prompts for an amount, validates it, and debits the account."""
    amount = get_valid_amount("Enter withdrawal amount: ₹")

    if amount is None:
        return

    # Reject zero or negative withdrawals
    if amount <= 0:
        print("\n❌ Withdrawal amount must be greater than ₹0.00.\n")
        return

    # Reject if insufficient funds
    if amount > account.balance:
        print(f"\n❌ Insufficient funds. Your balance is {format_currency(account.balance)}.\n")
        return

    account.debit(amount)
    print(f"\n✅ Successfully withdrew {format_currency(amount)}.")
    print(f"   Remaining balance: {format_currency(account.balance)}\n")


def show_statement(account: Account) -> None:
    """Displays the full transaction history in a formatted table."""
    transactions = account.transactions

    if not transactions:
        print("\n📄 No transactions found.\n")
        return

    # Table header
    print("\n" + "=" * 55)
    print(f"{'No.':<5} {'Type':<14} {'Amount':>12}   {'Date & Time':<19}")
    print("-" * 55)

    # Transaction rows
    for idx, txn in enumerate(transactions, start=1):
        print(
            f"{idx:<5} "
            f"{txn['type']:<14} "
            f"{format_currency(txn['amount']):>12}   "
            f"{txn['timestamp']:<19}"
        )

    print("=" * 55)
    print(f"  Current Balance: {format_currency(account.balance)}")
    print()
