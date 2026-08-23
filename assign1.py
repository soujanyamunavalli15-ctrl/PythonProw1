#Temperature converter Celsius to Fahrenheit

def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit
C=float(input("enter temperature in C "))
F=celsius_to_fahrenheit(C)
print("Temperature in Fahrenheit: ",F)