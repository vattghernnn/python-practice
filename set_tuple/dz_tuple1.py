student = ("Tymofii", 16, "Python")

name, age, language = student

print(name)
print(age)
print(language)

words = ["python", "code", "list", "python", "set", "code", "tuple"]

unique_words = set(words)

print(len(unique_words))

if "tuple" in unique_words:
    print("Слово уже есть в множестве")
else:
    unique_words.add("tuple")

unique_words.add("loop")
unique_words.remove("list")

print(unique_words)
