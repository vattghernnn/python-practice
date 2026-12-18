Positive = 0
Negative = 0
Zeros = 0
for i in range(6):
    num = int(input("Enter a number: "))
    if num > 0:
        Positive += 1
    elif num < 0:
        Negative += 1
    else:
        Zeros += 1

print(f"Positive: {Positive} ")
print(f"Negative: {Negative} ")
print(f"Zeros: {Zeros} ")
