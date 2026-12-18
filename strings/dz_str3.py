s = input("Enter a string: ")
digit = 0
letters = 0
spaces = 0
for i in range(len(s)):
    if s[i].isalpha():
        letters += 1
    elif s[i].isdigit():
        digit += 1
    else:
        spaces += 1
print(f"Letters: {letters}")
print(f"Digits: {digit}")
print(f"Spaces: {spaces}")
