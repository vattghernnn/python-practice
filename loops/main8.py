attempts = 6

for i in range(6):
    n = int(input("Enter a number: "))
    if n > 0:
        attempts = attempts - 1
    elif n < 0:
        attempts = attempts - 1
    else:
        break





