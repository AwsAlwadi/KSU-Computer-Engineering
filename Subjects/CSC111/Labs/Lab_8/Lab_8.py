TARGET_SALE = 220
def analyze_sales(sales, discount):
    sales_copy = sales[:]
    count = 0
    for sale in range(len(sales_copy)):
        sales_copy[sale] -= discount
        if sales_copy[sale] >= TARGET_SALE:
            count += 1
    average = sum(sales_copy) / len(sales_copy)
    is_same = (sales is sales_copy)
    return sales_copy, average, count, is_same
def main():
    sales = [150, 200, 250, 300]
    print(f'Memory ID (before): {id(sales)}')
    discount = int(input('Enter discount amount: '))
    sales_copy, average, count, is_same = analyze_sales(sales, discount)
    print(f'Memory ID (after): {id(sales_copy)}')
    print(f'Average sales: {average:.2f}')
    print(f'Days reaching target: {count}')
    print(f'Is same object in memory: {is_same}')
main()