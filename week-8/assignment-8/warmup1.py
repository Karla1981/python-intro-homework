# Write a loop that asks the user to enter a number
while True:
    try:
        user_input = float(input("Enter a number: "))
        break
    except ValueError:
        print("That's not a valid number. Try again.")
print(f"You entered: {user_input}")
