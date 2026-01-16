import sys

# Get the count of arguments (including program name)
count = len(sys.argv)
total = 0

# Loop through arguments (skip first which is program name)
while count > 1:
    count -= 1
    total += float(sys.argv[count])

print("Total is", total)
