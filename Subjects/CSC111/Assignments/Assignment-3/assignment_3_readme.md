# Assignment 4: Savings Plan Comparison

A simple Python program that compares two savings plans (**Standard** vs. **Promotional**) over a given deposit period using simple interest.

---

## 📋 Overview
The program takes user input for a depositor's details and calculates the interest and final balance for two savings plans:
1. **Standard Plan:** Uses a default annual interest rate of `5%` (`0.05`) and `0.00 SAR` fee.
2. **Promotional Plan:** Uses a custom annual interest rate and a one-time promotional fee (waived if the deposit is at least `5,000 SAR` or the duration is at least `12` months).

Finally, it compares the final balances and recommends the better plan (choosing **Standard** in case of a tie).

---

## ⚙️ Requirements
- **Python 3.x** (No external libraries required)

---

## 🚀 How to Run
1. Save the Python code in a file (e.g., `assignment4.py`).
2. Open your terminal or IDE (such as PyCharm or VS Code).
3. Run the script:
   ```bash
   python assignment4.py
   ```
4. Enter the requested details when prompted.

---

## 💡 Example Run

**Input:**
```text
Depositor name:   sara ali
Deposit: 1200
Months: 6
Promotional annual rate (%): 9
Promotional fee: 30
```

**Output:**
```text
Depositor: Sara Ali
Standard interest: 30.00 SAR
Standard balance: 1230.00 SAR
Promotional interest: 54.00 SAR
Promotional balance: 1224.00 SAR
Promotional fee paid: 30.00 SAR
Selected plan: Standard
```

---

## 🧩 Code Structure
- `project_savings(principal, months, annual_rate=0.05, fee=0.0)`: Calculates simple interest and returns `(interest, final_balance)`.
- `main()`: Handles user input, applies the fee-waiver condition, calls `project_savings` for both plans, formats the output, and selects the winning plan.