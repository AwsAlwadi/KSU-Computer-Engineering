# Order Delivery Calculator

A simple Python script that calculates discounts and delivery fees based on membership status, order total, and distance.

## 📌 Features

1. **Member Discount**: 10% discount applied for members (`is_member == 'yes'`).
2. **Free Delivery**: Free shipping for orders within 30 km if:
   * The customer has a premium membership (`is_premium == 'yes'`).
   * The order total is 30 or more (`order_total >= 30`).
3. **Delivery Fee Tiers** (for non-free delivery within 30 km):
   * Up to 5 km: **5**
   * 5.1 km to 15 km: **10**
   * 15.1 km to 30 km: **20**
4. **Out of Range**: Displays an unserviceable area message if the distance exceeds 30 km.

## 🚀 How to Run

1. Make sure Python is installed on your system.
2. Run the script via Terminal or Command Prompt:

```bash
python main.py
```

## 📥 Required Inputs

* `order_total`: Total cost of the order (numeric).
* `is_member`: Membership status (`yes` / `no`).
* `is_premium`: Premium membership status (`yes` / `no`).
* `distance`: Delivery distance in kilometers (numeric).