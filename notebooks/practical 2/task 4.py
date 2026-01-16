# single, doubly triple quotes

# task: using only double quotes with escape sequences
comment = "I would have \"thought\" you knew better!"
print(comment)

# task: print text with special characters using escape sequences
print("This text includes characters such as '\\' '\"' and \"'\",\n\tThis is a new line that starts with a tab\n\t\tThis new line starts with two tabs")

# task: print backslashes pattern
print("\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\nHello there!\n\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\")

# task: using triple quotes (no escape sequences)
print("""This text spans three lines,
and includes both single ('),
and double quotes (").""")