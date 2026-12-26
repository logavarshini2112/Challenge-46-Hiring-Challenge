
# Day 3 - Variables, Data Types and Input/Output

# Q1. Student Details
print("Q1 - Student Details")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
mark = float(input("Enter your mark: "))

print("Name:", name)
print("Age:", age)
print("Mark:", mark)


# Q2. Add Two Numbers
print("\nQ2 - Addition")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

total = a + b
print("Sum:", total)


# Q3. Area of Rectangle
print("\nQ3 - Area of Rectangle")

length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

area = length * breadth
print("Area:", area)


# Q4. Celsius to Fahrenheit
print("\nQ4 - Temperature Conversion")

celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print("Temperature in Fahrenheit:", fahrenheit)


# Q5. Simple Bill Calculator
print("\nQ5 - Bill Calculator")

item = input("Enter item name: ")
price = float(input("Enter item price: "))
quantity = int(input("Enter quantity: "))

bill = price * quantity

print("Item:", item)
print("Price:", price)
print("Quantity:", quantity)
print("Total Bill:", bill)
