#Fuel Cost Calculator

# Taking important information
total_distance = float(input("Enter total distance:"))
car_mileage = float(input("Enter car mileage:"))
petrol_price = float(input("Enter petrol price:"))

# Calculating
fuel_required = total_distance / car_mileage
total_fuel_cost = fuel_required * petrol_price

# Printing the finalized value
print("Fuel required:", fuel_required)
print("Total fuel cost:", total_fuel_cost)