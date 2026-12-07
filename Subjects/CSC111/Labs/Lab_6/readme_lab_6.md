# Lab 6: Daily Sales Analysis

## Description
A Python program using NumPy to analyze daily sales values after applying a percentage increase.

## Features
- Stores daily sales in a NumPy array (`[90, 95, 140, 80, 160, 100]`) and defines `SALES_TARGET = 100`.
- Defines `analyze_data(sales_values, increase)` to calculate adjusted sales, average sales, and the number of days reaching the target (`>= SALES_TARGET`).
- Displays the updated sales array, the average formatted to 2 decimal places, and the target count.

## Sample Output
```text
Enter percentage increase: 10
Adjusted sales: [ 99.  104.5 154.   88.  176.  110. ]
Average sales: 121.92
Days reaching target: 4
```