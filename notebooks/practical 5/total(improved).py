import sys

# Get the count of arguments
count = len(sys.argv)
total = 0

# Check if arguments were provided
if count <= 1:
    print("no arguments were provided")
else:
    # Loop through arguments (skip program name)
    index = 1
    while index < count:
        total += float(sys.argv[index])
        index += 1
    
    # Calculate and display results
    num_values = count - 1
    average = total / num_values
    print("Total is", total)
    print("Average is", average)