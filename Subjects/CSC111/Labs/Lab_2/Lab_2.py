order_total = float(input("Enter order total: "))
is_member = input("Is member (yes/no): ").lower()
is_premium = input("Is premium (yes/no): ").lower()
distance = float(input("Enter distance in km: "))

if distance > 30:
    print("Sorry, delivery distance is out of range.")
else:
    # 1. حساب الخصم
    if is_member == "yes":
        discount = order_total * 0.10
    else:
        discount = 0

    total_after_discount = order_total - discount

    # 2. حساب رسوم التوصيل
    if is_premium == "yes" or order_total >= 30:
        delivery_fee = 0
    elif distance <= 5:
        delivery_fee = 5
    elif distance <= 15:
        delivery_fee = 10
    else:
        delivery_fee = 20

    # 3. المجموع النهائي
    final_total = total_after_discount + delivery_fee

    print("Discount:", discount)
    print("Delivery fee:", delivery_fee)
    print("Final total:", final_total)