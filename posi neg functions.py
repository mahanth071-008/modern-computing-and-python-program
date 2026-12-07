def calculate_sum(n):
    positive_sum = 0
    negative_sum = 0
    for i in range(1, n + 1):
        if i > 0:
            positive_sum += i
        else:
            negative_sum += i
    return positive_sum, negative_sum

num = int(input("Enter an integer: "))
p, n = calculate_sum(num)
print("Positive Sum =", p)
print("Negative Sum =", n)