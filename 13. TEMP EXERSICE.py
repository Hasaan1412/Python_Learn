# CONVERT TEMPERATURE EXCERISES

temp = float(input("Enter temperature: "))
unit = input("Enter unit Celcius or Kelivn (C/K): ")

if unit == "K":
    converted = temp - 273
    print(f"Temp in celcius is: {converted}")
elif unit == "C":
    converted = temp + 273
    print(f"Temp in kelvin is: {converted}")
else:
    print("Invalid operator")