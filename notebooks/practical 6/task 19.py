# task: use sequence unpacking to extract address values
address = (123, "kathmandu", "44600")

# unpack tuple into individual variables
house_num, street, postcode = address

# print the unpacked values
print(f"House Number: {house_num}")
print(f"Street: {street}")
print(f"Postcode: {postcode}")