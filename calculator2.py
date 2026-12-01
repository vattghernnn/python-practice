x = int(input("Enter a number: "))
y = int(input("Enter another number: "))
 
print("1. Додавання")
print("2. Віднімання")
print("3. Множення")
print("4. Ділення")
operator = input("Що будемо робити з цими числами? ")

match operator:
    
    case '1':
        print("the result is ", x + y)
    case '2':
        print("the result is ", x - y)
    case '3':
        print("the result is ", int(x * y))
    case '4':
        if y == 0:
            print("you can't divide by zero")
        elif x == 0:
            print("you can't divide by zero")
        else:
            print("the result is ", float(x / y))
    case _:
        print("я не знаю такого символа!")



