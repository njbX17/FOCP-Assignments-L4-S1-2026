# task: Open file in append mode and add extra line

f = open("info.txt", "a")
f.write("\nthis is an extra line")

f.close()