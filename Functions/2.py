#2.Weather Reporter

# Define weather_report(temp)
# If temp > 30 → print("It's a hot day! Stay hydrated.")
# If 20 <= temp <= 30 → print("Nice and warm outside!")
# If temp < 20 → print("It's a bit chilly today!")

# def weather_report(temp):
#     if temp>30:
#         print("It is a hot day! Stay hydrated.")
#     elif 20<= temp <=30:
#         print("Nice and warm outside!")
#     else:
#         print("it.s a bit chilly today!")
# weather_report(25)

def weather_report(temp):
    if temp>30:
        return "It is a hot day! Stay hydrated!"
    elif 20<= temp <=30:
        return "Nice and warm outside!"
    else:
        return "it.s a bit chilly today!"
print(weather_report(25))
