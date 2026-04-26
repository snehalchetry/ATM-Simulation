# 🏧 ATM Simulation — Python Project

A command-line ATM simulator built with Python, demonstrating **object-oriented programming**, **modular package architecture**, and **input validation** best practices.

---

## 📋 Table of Contents

- [About](#about)
- [Features](#features)
- [Project Structure](#project-structure)
- [How to Run](#how-to-run)
- [Sample Output](#sample-output)
- [Modules Overview](#modules-overview)
- [Concepts Used](#concepts-used)

---

## About

This project simulates basic ATM operations such as checking balance, depositing money, withdrawing money, and viewing transaction history. It is designed following a **clean package architecture** where each module has a single, well-defined responsibility.

---

## Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | **Check Balance** | Displays the current account balance formatted as currency |
| 2 | **Deposit Money** | Accepts an amount, validates it, and adds it to the balance |
| 3 | **Withdraw Money** | Deducts the amount after checking for sufficient funds |
| 4 | **Transaction Statement** | Shows full history with type, amount, and date-time |
| 5 | **Input Validation** | Handles non-numeric and invalid inputs gracefully |

---

## Project Structure

```
ATM/
├── main.py                 # Entry point — contains only the menu loop
└── atm/                    # Core package — all business logic lives here
    ├── __init__.py          # Package initializer, re-exports key components
    ├── account.py           # Account class (balance, transaction history)
    ├── operations.py        # Business logic (deposit, withdraw, balance, statement)
    └── utils.py             # Helper functions (input validation, currency formatting)
```

### Why this structure?

- **`main.py`** has zero business logic — it only runs the menu and delegates to the `atm` package.
- **`account.py`** encapsulates all account state behind a class with private attributes.
- **`operations.py`** contains pure functions that receive an `Account` object and perform operations.
- **`utils.py`** centralises input validation and formatting so it's reused, not duplicated.

---

## How to Run

### Prerequisites

- Python 3.10 or higher

### Steps

```bash
# 1. Clone or download the project
cd ATM

# 2. Run the simulator
python main.py
```

No external dependencies required — uses only Python standard library modules (`datetime`, `typing`).

---

## Sample Output

```
🏧 Welcome to the ATM Simulator!
============================
       ===== ATM MENU =====
       1. Check Balance
       2. Deposit Money
       3. Withdraw Money
       4. Transaction Statement
       5. Exit
============================
Select an option (1-5): 1

💰 Your current balance is: ₹1,000.00

Select an option (1-5): 2
Enter deposit amount: ₹500

✅ Successfully deposited ₹500.00.
   New balance: ₹1,500.00

Select an option (1-5): 3
Enter withdrawal amount: ₹200

✅ Successfully withdrew ₹200.00.
   Remaining balance: ₹1,300.00

Select an option (1-5): 4

=======================================================
No.   Type           Amount        Date & Time
-------------------------------------------------------
1     Deposit        ₹500.00       2026-04-26 16:45:12
2     Withdrawal     ₹200.00       2026-04-26 16:45:30
=======================================================
  Current Balance: ₹1,300.00

Select an option (1-5): 5

👋 Thank you for using the ATM. Goodbye!
```

---

## Modules Overview

### `account.py` — The Account Class

| Member | Type | Purpose |
|--------|------|---------|
| `_balance` | `float` | Stores current balance (private) |
| `_transactions` | `list[dict]` | Stores transaction history (private) |
| `balance` | property | Read-only access to balance |
| `transactions` | property | Returns a copy of the transaction list |
| `credit(amount)` | method | Adds funds and logs a "Deposit" transaction |
| `debit(amount)` | method | Deducts funds and logs a "Withdrawal" transaction |

### `operations.py` — Business Logic Functions

| Function | Description |
|----------|-------------|
| `display_balance(account)` | Prints formatted balance |
| `deposit(account)` | Validates input → credits account → shows confirmation |
| `withdraw(account)` | Validates input → checks funds → debits account |
| `show_statement(account)` | Prints transaction history as a formatted table |

### `utils.py` — Helper Functions

| Function | Description |
|----------|-------------|
| `get_valid_amount(prompt)` | Prompts user, returns `float` or `None` on bad input |
| `format_currency(amount)` | Converts `1000.0` → `₹1,000.00` |

---

## Concepts Used

- **Object-Oriented Programming** — `Account` class with encapsulation (`_private` attributes, `@property`)
- **Modular Architecture** — Code split across multiple files in a Python package
- **Package Imports** — `__init__.py` re-exports for clean `from atm import ...` usage
- **Input Validation** — `try/except` for non-numeric input, boundary checks for negative values
- **Type Hints** — All functions annotated with parameter and return types
- **f-strings** — Used throughout for readable string formatting
- **datetime Module** — Timestamps on every transaction
- **Separation of Concerns** — UI (main.py) separated from logic (operations.py) and state (account.py)

---

> Built as a class project to demonstrate Python programming fundamentals and software design principles.
