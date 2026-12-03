# Ask the user for two numbers. Compute the result of dividing the first by the second.
try:
    num1 = int(input("Enter the numerator: "))
    num2 = int(input("Enter the denominator: "))

    result = num1 / num2
    print(result)
except ZeroDivisionError:
    print("Can't divide by zero - try a non zero denominator.")
else:
    print(f"{num1} / {num2} = {result}")