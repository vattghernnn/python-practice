numbers = []
for i in range(6):
    numbers.append(i)
    
print(numbers)

numbers = [i * 2 for i in range(6)]
print(numbers)


numbers = [i for i in range(10) if i % 2 == 0]
print(numbers)
