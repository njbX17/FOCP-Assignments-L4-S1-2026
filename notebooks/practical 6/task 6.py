# task: attempt to remove value 3
squares = [2, 4, 9, 16, 25, 36, 64, 81, 100, 121, 144, 169]

try:
    squares.remove(3)
except ValueError as e:
    print(f"Error: {e}")
    print("The value 3 was not present in the list")