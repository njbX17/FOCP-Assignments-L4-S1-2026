# task: read and display each line using a for in loop

f = open("info.txt")
for line in f:
    print(line)
f.close()