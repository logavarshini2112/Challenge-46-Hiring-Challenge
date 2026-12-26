
# DAY 4 - Conditional Statements and Loops
# Q1. Check whether a number is Positive, Negative or Zero.
# ANSWER 1:

num = int(input("Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
# Sample Input: 10
# Sample Output: Positive
# Q2. Check whether a number is Even or Odd.
# ANSWER 2:

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# Sample Input: 7
# Sample Output: Odd
# Q3. Print numbers from 1 to N using a for loop.
# ANSWER 3:

n = int(input("Enter N: "))

for i in range(1, n + 1):
    print(i)
# Sample Input: 5
# Sample Output: 1 2 3 4 5
# Q4. Find the sum of numbers from 1 to N using a while loop.
# ANSWER 4:

n = int(input("Enter N: "))

i = 1
total = 0

while i <= n:
    total = total + i
    i = i + 1

print("Sum:", total)
# Sample Input: 5
# Sample Output: Sum: 15
# Q5. Find the factorial of a number using a for loop.
# ANSWER 5:
n = int(input("Enter a number: "))

fact = 1

if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    for i in range(1, n + 1):
        fact = fact * i

    print("Factorial:", fact)
# Sample Input: 5
# Sample Output: Factorial: 120
