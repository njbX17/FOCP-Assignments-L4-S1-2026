# task: sort names alphabetically ignoring case
names = ["Eric", "anna", "Sophie", "sam"]

# Sort using lambda to convert to uppercase for comparison
names.sort(key=lambda n: n.upper())

print(names)
