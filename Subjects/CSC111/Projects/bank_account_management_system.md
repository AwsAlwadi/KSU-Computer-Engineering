# Bank Account Management System

A simple **Python** program for managing two bank accounts without using classes. It relies on dictionaries (`dict`) and functions to perform basic banking operations.

## Features & Operations

1. **Account Creation:** Creates a default account (`a1`) and reads details for the second account (`a2`) from the user, validating that the account number is 6 digits and the balance is non-negative.
2. **Print Account Info (`print_account`):** Displays the account number, holder name, balance in SAR, and account tier (`Standard` or `Premium`).
3. **Edit Account (`edit_account`):** Updates the account number, holder name, and balance for account `a1` based on validation rules.
4. **Deposit (`deposit`):** Adds a positive amount to the account balance.
5. **Bank Transfer (`transfer`):** Transfers money from one account to another while enforcing tier limits and transaction fees:
   * **Standard:** Maximum transfer limit of `10000`, with a `10.0` transfer fee.
   * **Premium:** For balances above `50000`, no transfer limit, with a `5.0` transfer fee.

## How to Run

1. Make sure **Python 3** is installed on your machine.
2. Save the source code in a Python file, such as `account.py`.
3. Run the program in your terminal or IDE using:
```bash
python account.py
```
4. Follow the on-screen prompts to enter account details and choose an option from the menu (`1` to `5`).