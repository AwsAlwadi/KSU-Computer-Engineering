import numpy as np
sales_values = np.array([90,95,140,80,160,100])
SALES_TARGET = 100
increase = int(input("Enter percentage increase:"))
def analyze_data(sales_values, increase):
    adjusted_sales = sales_values + (sales_values * (increase/100))
    days = 0
    for value in adjusted_sales:
        if value >= SALES_TARGET:
            days += 1
    average = sum(adjusted_sales) / len(adjusted_sales)
    return adjusted_sales, average, days
adjusted_sales, average, days = analyze_data(sales_values, increase)
print(f"Adjusted sales: {adjusted_sales}")
print(f"Average sales: {average:.2f}")
print(f"Days reaching target: {days}")