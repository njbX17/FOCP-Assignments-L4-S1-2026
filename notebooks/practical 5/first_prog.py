# Get a number from the user
number = input("Enter a number: ")

# Convert the string input to an integer
number = int(number)

# Display the number that was entered
print("The numbered entered was", number)

# Check if the number is even or odd
if (number % 2) == 0:
    print("That is an even number")
else:
    print("That is an odd number")

# Check if the number is divisible by 10
if (number % 10) == 0:
    print("The number is divisible by 10")
else:
    print("The number is not divisible by 10")
