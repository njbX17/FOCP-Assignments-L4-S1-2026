 # THE 'IF' STATEMENT

# task: check if someone is between 18 and 30 inclusive
age = 20
if age >= 18 and age <= 30:
    print("you are still young!")

# alternative using chaining:
if 18 <= age <= 30:
    print("You are still young!")

# task: if statement with extra elif clause for ages 30-40
age = int(input("Enter your age, "))
if age > 100:
    print("you are very old,")
    print("well done!")
elif age > 80:
    print("you are fairly old")
    print("pretty good!")
elif age > 40:
    print("you are middle aged")
    print("never mind")
elif age > 30:
    print("you are entering middle age")
    print("time flies!")
else:
    print("you are not very old - yet")

# task: rewrite name input with explicit boolean expression
name = input("Enter your name: ")
if name != "":
    print("Your name is", name)
else:
    print("Name not entered")