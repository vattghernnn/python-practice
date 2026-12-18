author = {
    
    "name": "Kolya",
    "age": 18,
    "is_mentor": True,
}


# for pair in author.keys():
#     print(pair)

# print(f"Ключи: {author.keys()}")

# for pair in author.values():
#     print(pair)

# print(f"Значения: {author.values()}")


for key,value in author.items():
    print(f"Ключ: {key}, Значение: {value}")

print(author.items())
