def calculate_discount(price, discount_percent):
    """
    Calculates the final price after a discount.
    
    Args:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage.

    Returns:
        float: The final price after the discount, or the original price if no discount is applied.
    """
    # Check if the discount is 20% or higher
    if discount_percent >= 20:
        # Calculate the discount amount
        discount_amount = price * (discount_percent / 100)
        # Return the final price
        return price - discount_amount
    else:
        # Return the original price if the discount is too low
        return price

# --- Main program flow ---

# Prompt the user for input and convert to floating-point numbers
try:
    original_price = float(input("Enter the original price of the item: "))
    discount_percentage = float(input("Enter the discount percentage: "))

    # Call the function with user input
    final_price = calculate_discount(original_price, discount_percentage)

    # Print the result based on whether a discount was applied
    if final_price < original_price:
        print(f"The final price after the discount is: ${final_price:.2f}")
    else:
        print(f"No discount was applied. The original price is: ${original_price:.2f}")

except ValueError:
    print("Invalid input. Please enter valid numbers for price and discount.")