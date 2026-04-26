"""
utils.py — Input validation and formatting helpers.

Keeps repetitive validation logic out of operations.py and main.py.
"""


def get_valid_amount(prompt: str) -> float | None:
    """
    Prompts the user for a numeric amount.

    Returns:
        The amount as a float if valid, or None if the input was non-numeric.
    """
    try:
        value = float(input(prompt))
        return value
    except ValueError:
        print("\n❌ Invalid input. Please enter a numeric value.\n")
        return None


def format_currency(amount: float) -> str:
    """Formats a float as Indian-style currency string (₹ with 2 decimals)."""
    return f"₹{amount:,.2f}"
