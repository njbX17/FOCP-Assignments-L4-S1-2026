# task: open, read, and close a text file

# open the file
f = open("info.txt")

# read and print the contents
file_contents = f.read()
print(file_contents)

# close the file
f.close()