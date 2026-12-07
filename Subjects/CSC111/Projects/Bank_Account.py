PREMIUM_MIN = 50000
STANDARD_LIMIT = 10000
STANDARD_FEE = 10.0
PREMIUM_FEE = 5.0


def edit_account(account, number, holder, balance):
    if len(number) == 6 and number.isdigit():
        account["number"] = number
    else:
        print("Error: account number format is invalid.")
    account["holder"] = holder
    if balance >= 0:
        account["balance"] = balance
    else:
        print("Error: balance cannot be negative.")


def get_tier(account):
    if account["balance"] > PREMIUM_MIN:
        return "Premium"
    return "Standard"


def deposit(account, amount):
    if amount > 0:
        account["balance"] += amount
    else:
        print("Error: deposit amount must be positive.")


def transfer(account, other, amount):
    if amount <= 0:
        return -1
    if get_tier(account) == "Standard":
        if amount > STANDARD_LIMIT:
            return -2
        fee = STANDARD_FEE
    else:
        fee = PREMIUM_FEE
    cost = amount + fee
    if cost > account["balance"]:
        return -3
    account["balance"] -= cost
    deposit(other, amount)
    return 1


def print_account(account):
    print(
        f"Account Number: {account['number']}, Holder: {account['holder']}, "
        f"Balance: {account['balance']}SAR (Tier: {get_tier(account)})"
    )


# ----------------- main program -----------------
a1 = {"number": "000000", "holder": "Unknown", "balance": 0.0}
print("a1 created.")

number = input("Enter a2's account number: ")
holder = input("Enter a2's holder name: ")
balance = float(input("Enter a2's balance: "))
if not (len(number) == 6 and number.isdigit()):
    print("Error: account number format is invalid.")
    number = "000000"
if balance < 0:
    print("Error: balance cannot be negative.")
    balance = 0.0
a2 = {"number": number, "holder": holder, "balance": balance}
print("a2 created.")

option = 0
while option != 5:
    print("-------------------------------------")
    print("Choose from the following options:")
    print("1- Print a1 and a2 Information.")
    print("2- Edit a1 Information.")
    print("3- Deposit to a1.")
    print("4- Transfer from a1 to a2.")
    print("5- Exit")
    option = int(input("Enter your option: "))
    if option == 1:
        print_account(a1)
        print_account(a2)
    elif option == 2:
        number = input("Enter a1's new account number: ")
        holder = input("Enter a1's new holder name: ")
        balance = float(input("Enter a1's new balance: "))
        edit_account(a1, number, holder, balance)
        print_account(a1)
    elif option == 3:
        deposit(a1, float(input("Enter deposit amount: ")))
    elif option == 4:
        code = transfer(a1, a2, float(input("Enter transfer amount: ")))
        if code == 1:
            print("Transfer successful!")
            print("Sender:")
            print_account(a1)
            print("Recipient:")
            print_account(a2)
        elif code == -1:
            print("Transfer failed: Amount must be positive.")
        elif code == -2:
            print("Transfer failed: Amount exceeds limit.")
        else:
            print("Transfer failed: Cost exceeds balance.")
    elif option == 5:
        print("Goodbye!")
    else:
        print("Wrong option, try again!")