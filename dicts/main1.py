author = {
    
    "name": "Kolya",
    "surname": "asdfd",
    "age": 18,
}

print(author["surname"])
print(author.get("surname", "Bober"))

author["age"] = 19
author["is_mentor"] = True
deleted_name = author.pop("name")


print(author, deleted_name)
