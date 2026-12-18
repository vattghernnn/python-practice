city = "kiEV"

print(len(range(4)))


print(city.capitalize())
print(city.upper())
print(city.lower())

phone_number = '     +380978090758     '
if phone_number.strip().startswith("+380"):
    print("Украинский номер")
else:
    print("Неизвестный номер")

print(phone_number.endswith("758"))