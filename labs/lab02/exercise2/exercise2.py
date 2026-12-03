# Lab 02 Exercise 2: Kedai Order

def calculate_discount(item_price,quantity):
    subtotal = item_price * quantity
    if subtotal >= 200:
        discount = subtotal * 0.15
    elif subtotal >= 100:
        discount = subtotal * 0.10
    elif subtotal >= 50:
        discount = subtotal * 0.05
    else:
        discount = 0
    after_discount = subtotal - discount

    return after_discount

def calculate_delivery_fee(after_discount,distance_km):
    if after_discount >= 80:
        delivery_fee = 0
    elif distance_km <= 5:
        delivery_fee = 5
    else:
        delivery_fee = 5 + (distance_km - 5) * 1.50 

    return delivery_fee

price1 = calculate_discount (12.50,4)
total1 = price1 + calculate_delivery_fee (price1,8)

price2 = calculate_discount (35,3)
total2 = price2 + calculate_delivery_fee (price2,8)

price3 = calculate_discount (18.90,12)
total3 = price3 + calculate_delivery_fee (price3,6)

print(f"Order 1: RM{total1:.2f}")
print(f"Order 2: RM{total2:.2f}")
print(f"Order 3: RM{total3:.2f}")