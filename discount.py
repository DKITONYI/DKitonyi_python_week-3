def calculate_discount(price, discount_percent):
    """Calculate the final price after applying discount if it's 20% or higher"""
    if discount_percent >= 20:
        discounted_price = price * (1 - discount_percent / 100)
        
        return int(discounted_price) if discounted_price.is_integer() else discounted_price
    else:
        
        return int(price) if price.is_integer() else price


original_price = float(input("Enter the original price of the item: "))
discount = float(input("Enter the discount percentage: "))


final_price = calculate_discount(original_price, discount)
print("The final price after discount is:", final_price)