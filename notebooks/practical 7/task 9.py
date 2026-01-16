# task: use popitem() to remove key:value pairs
stock = {"apple": 10, "banana": 15, "orange": 11, "pear": 50}

print("Original stock:")
print(stock)

# use popitem() to remove the last inserted item
removed_item = stock.popitem()
print(f"\nRemoved item: {removed_item}")

removed_item2 = stock.popitem()
print(f"Removed item: {removed_item2}")

print("\nStock after removals:")
print(stock)