user = {"name": "Tymofii", "surname": "Yermolenko", "age": 16, "city": "Kiev"}
print(user["name"])
print(user.get("surname"))
user["city"] = "Zhytomyr"
user["learning_python"] = True
deleted_city = user.pop("city")
for key,value in user.items():
    print(f"Ключ: {key}, Значение: {value}")
