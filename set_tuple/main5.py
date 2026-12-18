my_set1 = {1, 2, 3, 4, 5}
my_set2 = {3, 4, 6, 7, 8}

# Объединение
print(my_set1 | my_set2) # {1, 2, 3, 4, 5, 6, 7, 8}

# Пересечение
print(my_set1 & my_set2) # {3, 4}

# Разность
print(my_set1 - my_set2) # {1, 2, 5}
print(my_set1 - my_set2) # {8, 6, 7}

# Симетрическая разность
print(my_set1 ^ my_set2) # {1, 2, 5, 6, 7, 8}

