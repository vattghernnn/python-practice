result = 0
count = 0
while True:
    num = int(input("Enter a number: "))
    if num == 0:
        break
    else:
        result += num
        count += 1


if count == 0:
    print("Не введено ни одного числа.")
else:
    average = result / count
    print(f"Sum: {result}")
    print(f"Count: {count}")
    print(f"Average: {average}")


