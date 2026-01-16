import random

password = input("Enter your password: ")

if len(password) < 9:
    print("Password too short.")
else:
    for i in range(3):
        position = random.randint(1, len(password))
        guess = input(f"\nEnter letter at position {position}: ")

        if guess == password[position - 1]:
            print("\nCorrect")
        else:
            print("\nSecurity check failed.")
            break
    else:
        print("\nSecurity check passed.")
