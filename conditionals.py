def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price

# Get user input
try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(price, discount_percent)

    if discount_percent >= 20:
        print("Discount applied.")
        print("Final price after discount:", final_price)
    else:
        print("No discount applied.")
        print("Final price:", final_price)

except ValueError:
    print("Please enter valid numeric values.")
