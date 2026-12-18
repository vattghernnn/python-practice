numbers = [4, 7, 10, 15, 18, 21, 24]
for i in numbers:
    print(i)

even_numbers = [i for i in numbers if i % 2 == 0]
print(even_numbers)

higher_than_10_numbers = [i for i in numbers if i > 10]
print(len(higher_than_10_numbers))

for index, number in enumerate(numbers):
    print(index, number)
