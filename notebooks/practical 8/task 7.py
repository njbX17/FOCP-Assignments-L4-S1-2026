# task: read and display each line using readline() method

# open the file
f = open("info.txt")

# read and display each of the three lines
line1 = f.readline()
print(line1)

line2 = f.readline()
print(line2)

line3 = f.readline()
print(line3)

# close the file
f.close()