# task: make a copy of colours list using copy()
colours = ["red", "green", "yellow", "blue", "red"]

# create a proper copy
new_colours = colours.copy()

# make changes to original list
colours.append("black")
colours.append("white")

# print both lists to verify the copy is independent
print(f"Original list: {colours}")
print(f"Copied list: {new_colours}")
