# LOOP WITH BREAK AND CONTINUE

# task: running total with for loop
numbers = [10, 20, 30, 90, 200, 30, 22, 11]
total = 0
for num in numbers:
    total += num
    print("Running total:", total)

# task: amend to break if value over 100
numbers = [10, 20, 30, 90, 200, 30, 22, 11]
total = 0
for num in numbers:
    if num > 100:
        break
    total += num
    print("Running total:", total)

# task: print message only if loop completes normally (no break)
numbers = [10, 20, 30, 90, 200, 30, 22, 11]
total = 0
for num in numbers:
    if num > 100:
        break
    total += num
    print("Running total:", total)
else:
    print("all numbers processed")