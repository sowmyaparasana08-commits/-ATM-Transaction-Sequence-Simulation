# -ATM-Transaction-Sequence-Simulation
ATM Transaction Sequence Simulation
Student Information
- Name: P.Sowmya
- Roll Number: N26V01A0316
- Branch: CSE
- Section:section-4
- Case Study Title: ATM Transaction Sequence Simulation
1. Problem Statement
Develop a Python program to simulate a sequence of ATM transactions. The
program must process deposits and withdrawals, maintain the account balance,
enforce withdrawal limits, reject invalid transactions, and produce a summary
of all transactions, including successful and rejected operations.
2. Objectives
1. Simulate an ATM account with an opening balance.
2. Accept a sequence of deposit and withdrawal transactions.
3. Update the account balance after each successful transaction.
4. Reject zero or negative transaction amounts.
5. Enforce a maximum withdrawal amount per transaction.
6. Enforce a maximum total withdrawal limit for the simulation.
7. Reject withdrawals when the available balance is insufficient.
8. Maintain a record of transaction details and status.
9. Display total deposits, withdrawals, final balance, and transaction counts.
3. Assumptions
The following values are sample academic assumptions. They do not represent
the limits or rules of any real bank.
- Opening account balance: Rs. 5,000.
- Minimum valid transaction amount: Rs. 1.
- Maximum withdrawal per transaction: Rs. 2,000.
- Maximum total successful withdrawals in one simulation: Rs. 5,000.
- Minimum account balance: Rs. 0; overdrafts are not allowed.
- Deposits do not have a maximum limit in this simplified program.
- Only successful deposits and withdrawals affect the balance.
- A rejected transaction is recorded but does not change the balance.
- The daily withdrawal limit is simulated across the entered transaction
  sequence; the program does not use a real date or bank account.
- No PIN, card, network, or real banking information is used.
4. Algorithm
1. Start the program.
2. Set the opening balance to Rs. 5,000.
3. Initialize total deposits, total withdrawals, and transaction counters.
4. Read the number of transactions.
5. Repeat for each transaction:
   - Display the deposit and withdrawal options.
   - Read the transaction type and amount.
   - Validate the amount.
   - If the transaction is a deposit:
     - Reject the amount if it is less than Rs. 1.
     - Otherwise add it to the balance and total deposits.
   - If the transaction is a withdrawal:
     - Reject if the amount is less than Rs. 1.
     - Reject if the amount exceeds Rs. 2,000.
     - Reject if total withdrawals would exceed Rs. 5,000.
     - Reject if the amount exceeds the available balance.
     - Otherwise subtract it from the balance and update total withdrawals.
   - If the transaction type is invalid, reject it.
   - Record the transaction number, type, amount, balance, and status.
6. Display all recorded transactions.
7. Display total deposits, total withdrawals, final balance, and transaction
   counts.
8. Stop.
5. Flowchart
                +----------------+
                |     START      |
                +----------------+
                        |
                        v
          +-----------------------------+
          | Initialize opening balance  |
          | and transaction totals      |
          +-----------------------------+
                        |
                        v
          +-----------------------------+
          | Read number of transactions |
          +-----------------------------+
                        |
                        v
          +-----------------------------+
          | Read transaction type       |
          | and amount                  |
          +-----------------------------+
                        |
                        v
          +-----------------------------+
          | Is transaction a deposit?   |
          +-----------------------------+
                 /              \
               Yes               No
                |                 |
                v                 v
       +----------------+  +----------------------+
       | Is amount >= 1?|  | Is it a withdrawal?  |
       +----------------+  +----------------------+
          /       \              /          \
        Yes        No          Yes           No
         |          |           |             |
         v          v           v             v
   +-----------+ +----------+ +--------------------+
   | Add amount| | Reject   | | Check amount,      |
   | to balance| | deposit  | | per-transaction    |
   +-----------+ +----------+ | limit, total limit |
         |                    | and balance        |
         |                    +--------------------+
         |                       /          \
         |                    Valid       Invalid
         |                      |             |
         |                      v             v
         |                +-----------+  +----------+
         |                | Deduct    |  | Reject   |
         |                | withdrawal|  | withdrawal|
         |                +-----------+  +----------+
         |                      |             |
         +----------------------+-------------+
                                |
                                v
                    +-------------------------+
                    | Record transaction and  |
                    | updated balance/status |
                    +-------------------------+
                                |
                                v
                    +-------------------------+
                    | More transactions?      |
                    +-------------------------+
                         /             \
                       Yes              No
                        |                |
                        +----> Read      v
                              next  +----------------------+
                                    | Display transaction  |
                                    | and account summary  |
                                    +----------------------+
                                               |
                                               v
                                      +----------------+
                                      |      STOP      |
                                      +----------------+
6. Pseudocode
START

balance = 5000
total_deposits = 0
total_withdrawals = 0
successful_count = 0
rejected_count = 0
CREATE empty transaction list

READ transaction_count

FOR each transaction:
    READ transaction_type
    READ amount

    IF amount < 1:
        REJECT transaction

    ELSE IF transaction_type is DEPOSIT:
        balance = balance + amount
        total_deposits = total_deposits + amount
        MARK SUCCESS

    ELSE IF transaction_type is WITHDRAWAL:
        IF amount > 2000:
            REJECT: per-transaction limit exceeded
        ELSE IF total_withdrawals + amount > 5000:
            REJECT: total withdrawal limit exceeded
        ELSE IF amount > balance:
            REJECT: insufficient balance
        ELSE:
            balance = balance - amount
            total_withdrawals = total_withdrawals + amount
            MARK SUCCESS

    ELSE:
        REJECT: invalid transaction type

    UPDATE successful/rejected transaction count
    STORE transaction details and current balance

DISPLAY all transactions
DISPLAY total deposits and withdrawals
DISPLAY final balance
DISPLAY successful and rejected counts

STOP
7. Python Source Code
The complete program is in [`atm_simulation.py`](atm_simulation.py).

The program uses basic Python concepts: variables, arithmetic operators,
conditional statements, loops, functions, lists, dictionaries, and formatted
output. No external packages are required.
8. How to Execute
Requirement: Python 3 installed on your computer.
1. Download or clone this project.
2. Open a terminal or command prompt in the project folder.
3. Run:
python atm_simulation.py
On some systems, use:
python3 atm_simulation.py
4. Enter the number of transactions.
5. For each transaction, select deposit or withdrawal and enter the amount.
6. Review the transaction history and final account summary.
9. Test Cases
All test cases below start with an opening balance of Rs. 5,000 and assume
that each test is run as a separate simulation.
Test	Transaction	Expected result	Balance after transaction
1	Deposit Rs. 1,000	Successful deposit	Rs. 6,000
2	Withdraw Rs. 500	Successful withdrawal	Rs. 4,500
3	Withdraw Rs. 2,500	Rejected: per-transaction limit	Rs. 5,000
4	Withdraw Rs. 6,000	Rejected: insufficient balance (also exceeds single withdrawal limit)	Rs. 5,000
5	Deposit Rs. 0	Rejected: amount below minimum	Rs. 5,000
6	Withdraw Rs. -100	Rejected by input validation	Not accepted as input
7	Withdraw Rs. 2,000, then Rs. 2,000, then Rs. 1,500	First two successful; third rejected because total withdrawal would exceed Rs. 5,000 only if previous withdrawals total more than 3,500; here it is 5,500, so reject	Rs. 1,000
8	Enter invalid transaction option	Rejected: invalid transaction type	Rs. 5,000


Input validation tests
- Entering text instead of a number for the amount should display an error
  and ask again.
- Entering a negative amount should display an error and ask again.
- Entering zero should be rejected as below the minimum transaction amount.
- Entering a non-numeric transaction count should display an error and ask
  again.
10. Sample Output
Example transaction sequence:
- Opening balance: Rs. 5,000
- Deposit: Rs. 1,000
- Withdraw: Rs. 2,000
- Withdraw: Rs. 2,500 (rejected because it exceeds the per-transaction limit)
- Withdraw: Rs. 500
Expected summary:
                       ATM TRANSACTION SUMMARY

No.  Type             Amount (Rs.)   Balance (Rs.)                  Status
1    Deposit             1000.00        6000.00                   SUCCESS
2    Withdrawal          2000.00        4000.00                   SUCCESS
3    Withdrawal          2500.00        4000.00                  REJECTED
4    Withdrawal           500.00        3500.00                   SUCCESS

Opening balance       : Rs. 5,000.00
Total successful deposit: Rs. 1,000.00
Total successful withdrawal: Rs. 2,500.00
Final account balance : Rs. 3,500.00
Successful transactions: 3
Rejected transactions : 1
Run the program to generate the complete interactive output.
11. Conclusion
The ATM Transaction Sequence Simulation processes a series of deposits and
withdrawals while maintaining an accurate simulated account balance. It
enforces per-transaction and total withdrawal limits, checks for sufficient
funds, rejects invalid transactions, and records every transaction. The
summary displays total deposits, withdrawals, final balance, and successful
and rejected transaction counts. This case study demonstrates the use of
basic Python programming concepts to model a practical banking workflow.
12. Suggested Repository Structure
Python-Activity-Based-Learning/
|
+-- ATM-Transaction-Sequence-Simulation/
|   |
|   +-- atm_simulation.py
|   +-- README.md
|   +-- sample_output.txt
|
+-- README.md
+-- consolidated_report.pdf
For the full assignment, include actual execution screenshots and add this
case study to the consolidated PDF report. The main GitHub repository should
be named Python-Activity-Based-Learning, as specified in the instructions.
