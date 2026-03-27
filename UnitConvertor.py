def km_to_miles(km):
    return km * 0.621371

def kg_to_pounds(kg):
    return kg * 2.20462

def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32

value = float(input("Enter value: "))
conv_type = int(input("Enter conversion (1=km->mi, 2=kg->lb, 3=C->F): "))

if conv_type == 1:
    result = km_to_miles(value)
    print(value, "km =", result, "miles")
elif conv_type == 2:
    result = kg_to_pounds(value)
    print(value, "kg =", result, "pounds")
elif conv_type == 3:
    result = celsius_to_fahrenheit(value)
    print(value, "C =", result, "F")
else:
    print("Invalid conversion type")
