#6.Area Calculator

# Define area(shape, value1, value2)
# If shape == 'circle' → area
# If shape == 'rectangle' → area
# If shape == 'square' → area

# def area(shape, val1,val2):
#     if shape== 'circle':
#         ar=3.14*val1
#     elif shape=='rectangle':
#         ar=0.5*val1*val2
#     elif shape =='square':
#         ar=val1*val2
#     print(f"area of {shape} is {ar}")
# area('circle',4,0)

def area(shape, val1,val2):
    if shape== 'circle':
        ar=3.14*val1*val1
    elif shape=='rectangle':
        ar=0.5*val1*val2
    elif shape =='square':
        ar=val1*val2
    else:
        return "Invalid shape"
    return ar

res=area('circle',4,0)
print(f"area is {res}")