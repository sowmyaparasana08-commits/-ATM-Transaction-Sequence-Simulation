"""
ATM Transaction Sequence Simulation
-----------------------------------
Simulates a series of deposits and withdrawals, maintains an account balance,
enforces per-transaction and daily withdrawal limits, rejects invalid
transactions, and prints a transaction summary.

All limits and opening balance are sample academic values. They are not
connected to a real bank or ATM.
"""

# ------------------------- SAMPLE ATM SETTINGS -------------------------

OPENING_BALANCE = 5000.00
MINIMUM_BALANCE = 0.00
MAX_WITHDRAWAL_PER_TRANSACTION = 2000.00
MAX_TOTAL_WITHDRAWAL = 5000.00
MINIMUM_TRANSACTION_AMOUNT = 1.00


def process_deposit(balance, amount):
    """Process a valid deposit and return updated balance and status."""
    if amount < MINIMUM_TRANSACTION_AMOUNT:
        return balance, False, "Rejected: deposit must be at least Rs. 1.00"

    new_balance = balance + amount
    return new_balance, True, "Deposit successful"


def process_withdrawal(balance, amount, total_withdrawn):
    """Process a withdrawal after checking amount, balance, and limits."""
    if amount < MINIMUM_TRANSACTION_AMOUNT:
        return balance, total_withdrawn, False, "Rejected: amount must be at least Rs. 1.00"

    if amount > MAX_WITHDRAWAL_PER_TRANSACTION:
        return balance, total_withdrawn, False, (
            "Rejected: exceeds per-transaction limit of Rs. {:.2f}".format(
                MAX_WITHDRAWAL_PER_TRANSACTION))

    if total_withdrawn + amount > MAX_TOTAL_WITHDRAWAL:
        return balance, total_withdrawn, False, (
            "Rejected: daily withdrawal limit of Rs. {:.2f} exceeded".format(
                MAX_TOTAL_WITHDRAWAL))

    if amount > balance - MINIMUM_BALANCE:
        return balance, total_withdrawn, False, "Rejected: insufficient balance"

    new_balance = balance - amount
    new_total_withdrawn = total_withdrawn + amount
    return new_balance, new_total_withdrawn, True, "Withdrawal successful"


def display_transaction_summary(transactions, opening_balance, final_balance,
                                total_deposits, total_withdrawals,
                                successful_count, rejected_count):
    """Display all transactions and account summary."""
    print("\n" + "=" * 78)
    print("                       ATM TRANSACTION SUMMARY")
    print("=" * 78)
    print("{:<5}{:<15}{:>14}{:>16}{:>25}".format(
        "No.", "Type", "Amount (Rs.)", "Balance (Rs.)", "Status"))
    print("-" * 78)

    for transaction in transactions:
        print("{:<5}{:<15}{:>14.2f}{:>16.2f}{:>25}".format(
            transaction["number"],
            transaction["type"],
            transaction["amount"],
            transaction["balance"],
            transaction["status"]))

    print("-" * 78)
    print("Opening balance       : Rs. {:,.2f}".format(opening_balance))
    print("Total successful deposit: Rs. {:,.2f}".format(total_deposits))
    print("Total successful withdrawal: Rs. {:,.2f}".format(total_withdrawals))
    print("Final account balance : Rs. {:,.2f}".format(final_balance))
    print("Successful transactions:", successful_count)
    print("Rejected transactions :", rejected_count)
    print("=" * 78)


def read_non_negative_amount(prompt):
    """Read a numeric amount; reject non-numeric or negative input."""
    while True:
        try:
            amount = float(input(prompt))
            if amount < 0:
                print("Amount cannot be negative. Please try again.")
            else:
                return amount
        except ValueError:
            print("Invalid input. Please enter a numeric amount.")


def read_transaction_count():
    """Read the number of transactions to simulate."""
