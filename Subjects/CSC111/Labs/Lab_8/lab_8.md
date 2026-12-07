# 📊 Sales Analyzer

A simple Python script that applies a discount to a copy of daily sales, calculates the average, counts days reaching the target (`220`), and checks memory references (`id` and `is`).

## ✨ Features
- 💸 Subtracts a user-entered discount from a copied list without changing the original sales list.
- 🎯 Counts how many days reach or exceed the target sale (`220`).
- 📈 Computes the average sales formatted to 2 decimal places.
- 🧠 Compares memory IDs and checks whether the original and copied lists share the same memory object (`is`).

## 🚀 How to Run
1. Ensure **Python 3** is installed.
2. Run the file:
   python your_script_name.py
3. Type a discount integer when prompted.

## 📝 Sample Output
Memory ID (before): 140234567890128
Enter discount amount: 20
Memory ID (after): 140234567890448
Average sales: 217.50
Days reaching target: 2
Is same object in memory: False