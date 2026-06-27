def circle_area(radius):
    pi = 3.1416
    return round(pi * radius ** 2, 2)

def total_due(money, tax_rate):
    return round(money + (money * tax_rate), 2)

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * (5 / 9)

radius = int(input("Enter the radius: "))
print(circle_area(radius))

money = int(input("Enter money: "))
tax_input = input("Enter the tax rate: ")

tax_rate = int(tax_input.replace("%", "")) / 100

print(f"{total_due(money, tax_rate):.2f}")

fahrenheit = int(input("Enter the Fahrenheit temperature: "))
celsius = fahrenheit_to_celsius(fahrenheit)

print(f"{celsius:.6g}") 