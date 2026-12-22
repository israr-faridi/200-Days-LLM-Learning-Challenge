def calculate_fee(amount):      # <-- 'amount' = parameter (placeholder)
    fee = amount * 0.01
    return fee

result = calculate_fee(10000)    # <-- 5000 = argument (asal value)

print(result)






def apply_discount(price, discount_percent):
    final_price = price - (price * discount_percent / 100)
    return final_price

total = apply_discount(1200, 15)
print(total)

