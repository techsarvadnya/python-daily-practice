# Shopping Bill Calculator

# Taking information from the customer
name = input("Enter product name: ")
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount percentage: "))
total_price = price * quantity
discount_amount = total_price * discount / 100
final_amount = total_price - discount_amount

# Printing final price
print("Product:", name)
print("Total price:", total_price)
print("Discount:", discount_amount)
print("Final amount:", final_amount)