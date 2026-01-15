#4.Fruit Price Checker

# Define fruit_price(fruit)
# If 'apple' → price of apple is 120 Rs per kg
# If 'banana' → 50/kg
# If 'mango' → 120/kg
# Else → "Not available"

# def fruit_price(fruit):
#     if fruit=='apple':
#         print("price of apple is 120/kg")
#     elif fruit =='banana':
#         print("price ius 50/kg")
#     elif fruit=='mango':
#         print("price is 120/kg")
#     else:
#         print("Not available")
# fruit_price('mango')

def fruit_price(fruit):
    if fruit=='apple':
        return "price of apple is 120/kg"
    elif fruit =='banana':
        return "price ius 50/kg"
    elif fruit=='mango':
        return "price is 120/kg"
    else:
        return "Not available"
print(fruit_price('mango'))
