def project_savings(principal, months, annual_rate=0.05, fee=0.0):
    interest = principal * annual_rate * (months / 12)
    balance = principal + interest - fee
    return interest, balance

def main():
    depositor = input('Depositor name: ')
    deposit = int(input('Deposit : '))
    num_month = int(input('Month : '))
    rate = float(input('promotional annual rate (%): '))
    fee = int(input('promotional fee: '))
    if rate == 0 or fee == 0 or num_month == 0:
        print('Please enter a valid rate')
    standard_interest,standard_balance = project_savings(deposit, num_month)
    if deposit >= 5000 or num_month >= 12:
        actual_fee = 0.0
    else:
        actual_fee = fee
    promotional_interest, promotional_balance = project_savings(deposit, num_month, rate / 100, fee =actual_fee)
    print(f'Depositor name: {depositor.title().strip()}')
    print(f'Standard interest: {int(standard_interest):.2f} SAR')
    print(f'Standard balance: {int(standard_balance):.2f} SAR')
    print(f'Promotional interest: {int(promotional_interest):.2f} SAR')
    print(f'Promotional balance: {int(promotional_balance):.2f} SAR')
    print(f'Promotional fee paid: {actual_fee:.2f} SAR')
    if standard_balance > promotional_balance:
        print(f'Selected plan: Standard')
    elif standard_balance < promotional_balance:
        print(f'Selected plan: Promotional')
main()


