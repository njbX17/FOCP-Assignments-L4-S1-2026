# task: display name and age with specific formatting

name = "Donald"
age = 75


# strings left, numbers right
print(f"{name:15}{age:10}")

# right-aligned name, centered age
print(f"{name:>15}{age:^10}")

# custom fill characters
print(f"{name:@^15} - {age:#^10}")