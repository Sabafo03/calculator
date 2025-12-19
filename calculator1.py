x = float(input("Enter a Number:"))
y = float(input("Enter another Number:"))

operation = input("Choose an operation (+ - * / ** abs): ")

if operation == '+':
    print(x + y)

elif operation == '-':
    print(x - y)

elif operation == '*':
    print(x * y)

elif operation == '/':
    print(x / y) 

elif operation == "**":
    print(x ** y)

elif operation == "abs":
    print(abs(x), abs(y))
    
else:
    print("Invalid operation")  
