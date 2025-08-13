def calculate_discount(price, discount_percent):
    if discount_percent >=20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price
    
price = float(input("enter original price:"))
discount_percent = float(input("enter discount percent:"))
final_price = calculate_discount(price, discount_percent)
if discount_percent >= 20:
        print(f"Final price after {discount_percent}% discount: {final_price}")
else:
        print(f"No discount applied. Final price: {final_price}")