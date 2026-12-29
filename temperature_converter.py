
# Temperature Converter

celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print("Temperature in Fahrenheit:", fahrenheit)

if celsius >= 30:
    print("Weather is Hot")
elif celsius >= 15:
    print("Weather is Moderate")
else:
    print("Weather is Cold")
