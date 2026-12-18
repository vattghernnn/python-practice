# message = input()
# message = message.strip().lower()
#
# if message == "":
#     print("EMPTY")
# elif "spam" in message:
#     print("BLOCKED")
# else:
#     print(message)


# full_name = input("Enter your full name: ")
# full_name = full_name.strip().capitalize()
# print(full_name)
# print(f"{full_name[0]}.{full_name[-1]}")




s = input("Enter a string: ")
i = int(input("Enter an index: "))

if i < len(s):
    print(s[i])
else:
    print("IndexError")
