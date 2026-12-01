import os

age = input("Сколько тебе лет?: ")

if int(age) < 18:
    os.system("sudo shutdown -h now")
else:
    print("Здравствуйте")
