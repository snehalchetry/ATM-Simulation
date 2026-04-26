"""
main.py — Entry point for the ATM simulation.

This file contains ONLY the menu loop. All business logic is delegated
to the atm package (operations.py). This keeps main.py thin and readable.
"""

from atm import Account, display_balance, deposit, withdraw, show_statement


def main() -> None:
    """Runs the ATM menu loop until the user chooses to exit."""

    # Create a single account instance for the session
    account = Account(initial_balance=1000.0)

    print("\n🏧 Welcome to the ATM Simulator!")

    while True:
        # ── Menu Display ─────────────────────────────────────
        print("=" * 28)
        print("       ===== ATM MENU =====")
        print("       1. Check Balance")
        print("       2. Deposit Money")
        print("       3. Withdraw Money")
        print("       4. Transaction Statement")
        print("       5. Exit")
        print("=" * 28)

        choice = input("Select an option (1-5): ").strip()

        # ── Route to the correct operation ───────────────────
        if choice == "1":
            display_balance(account)

        elif choice == "2":
            deposit(account)

        elif choice == "3":
            withdraw(account)

        elif choice == "4":
            show_statement(account)

        elif choice == "5":
            print("\n👋 Thank you for using the ATM. Goodbye!\n")
            break

        else:
            print("\n❌ Invalid option. Please enter a number between 1 and 5.\n")


if __name__ == "__main__":
    main()
