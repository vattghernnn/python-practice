s = input("Enter a string: ")
i = int(input("Enter an index: "))
s = s.strip()
if 0 <= i < len(s):
    print(s[i])
    if s[i].isdigit():
        print("Digit")
    else:
        print("Not a digit")
else:
    print("IndexError")
