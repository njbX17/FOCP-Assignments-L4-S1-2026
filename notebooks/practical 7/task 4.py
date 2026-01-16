# task: perform set operations using methods instead of operators
staff = {"Pete", "Kelly", "Jon", "Paul", "Sally", "Sue"}
directors = {"Kelly", "Rupert", "Cyril", "Jon"}

# 1. union - Add members using union() method
staff = staff.union({"Mark", "Ringo"})
print("After union:")
print(staff)

# 2. intersection - Find common elements using intersection() method
staff_directors = staff.intersection(directors)
print("\nStaff who are also directors:")
print(staff_directors)

# 3. difference - Find elements in directors but not in staff
external = directors.difference(staff)
print("\nExternal directors:")
print(external)

# 4. symmetric difference - Find elements in either set, but not both
staff_or_external = directors.symmetric_difference(staff)
print("\nStaff or external (but not both):")
print(staff_or_external)