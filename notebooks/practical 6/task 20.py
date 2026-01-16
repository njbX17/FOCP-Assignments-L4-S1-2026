# task: call print() with and without tuple unpacking
address = (123, "Kathmandu", "44600")

# with * prefix - unpacks the tuple, elements passed as separate arguments
print("With unpacking:")
print(*address)

# without * prefix - passes the tuple as a single argument
print("\nWithout unpacking:")
print(address)
