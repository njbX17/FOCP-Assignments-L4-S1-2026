# task: read and display lines using 'with' statement

with open("info.txt") as f:
    for line in f:
        print(line)