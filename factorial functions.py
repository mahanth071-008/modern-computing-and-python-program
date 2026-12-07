def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact

num = int(input("Enter a positive number: "))
if num >= 0:
    print("Factorial =", factorial(num))
else:
    print("Please enter a positive number")