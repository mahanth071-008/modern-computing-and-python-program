def check_number(number):
    if number > 0:
        return "positive"
    elif number < 0:
        return "negative"
    else:
        return "zero"

try:
    value = int(input("Enter an integer: "))
    print(f"The number is {check_number(value)}.")
except ValueError:
    print("Please enter a valid integer.")