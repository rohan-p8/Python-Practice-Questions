def calculate_price(price, quantity, discount = 0):
    total_price = price * quantity
    price_after_discount = total_price - (total_price * discount)

    return price_after_discount

result = calculate_price(100, 5)
print(result)

print(calculate_price(100, 5,discount = 0.1))  # Output: 450.0