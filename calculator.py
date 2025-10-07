# Simple Calculator Program

# Function to perform the operation
def calculate(number1, number2, operation):
    if operation == '+':
        result = number1 + number2
    elif operation == '-':
        result = number1 - number2
    elif operation == '*':
        result = number1 * number2
    elif operation == '/':
        # Checking if division by zero is attempted
        if number2 != 0:
            result = number1 / number2
        else:
            result = "Error: Division by zero is undefined."
    else:
        result = "Error: Invalid operation."

    return result


# Ask the user to input two numbers and an operation
number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))
operation = input("Enter the operation (+, -, *, /): ")

# Perform the operation and print the result
result = calculate(number1, number2, operation)
print(f"{number1} {operation} {number2} = {result}")
