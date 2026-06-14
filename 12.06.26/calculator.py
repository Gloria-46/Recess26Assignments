print("Calculator Program!")
print("Enter numbers for operation.")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operation = int(input("Please select operation. \n 1. Add \n 2. Subtract \n 3. Divide \n 4. Multiply \n"))

if operation == 1:
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operation == 2:
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == 3:
    result = num1 / num2
    print(f"{num1} / {num2} = {result}")
elif operation == 4:
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
else:
    print("Invalid operation selected.")