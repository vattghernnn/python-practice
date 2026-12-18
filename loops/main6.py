true_password = "python123"
attempts = 3
while attempts > 0:
    password = input("Enter a password: ")
    if password != true_password:
        attempts -= 1
        print(f"Wrong! Attempts left: {attempts}.")
    else:
        print("Access granted!")
        break
    if attempts == 0:
        print("Access denied!")
        break

