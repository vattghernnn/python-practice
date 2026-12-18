is_sunny = input("Is it sunny? (yes/no): ").lower() == "yes"
is_weekend = input("Is it weekend? (yes/no): ").lower() == "yes"

if is_sunny and is_weekend:
    print("Идеальный день для прогулки!")
elif is_sunny and not is_weekend:
    print("Погода хорошая, но нужно поработать")
elif not is_sunny and is_weekend:
    print("Можно остаться дома и отдохнуть!")
else:
    print("Рабочий день с плохой погодой")
