maximum = None


while True:
    n = int(input("Enter a number: "))
    if n == 0:
        break
    if maximum is None or n > maximum:
        maximum = n

if maximum is None:
    print("No numbers entered")
else:
    print(f"Максимальне число: {maximum}")




