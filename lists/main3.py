my_list = [3,5,26]

my_list.append(10)
print(my_list)

my_list.insert(2,1)
print(my_list)

deleted = my_list.pop(0)
print(f"my_list: {my_list} | Deleted: {deleted}")

my_list.remove(26)
print(my_list)

my_list.sort()
print(my_list)
