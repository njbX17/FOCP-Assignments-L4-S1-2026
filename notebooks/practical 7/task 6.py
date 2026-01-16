# task: use methods for set comparison instead of operators
staff = {"Pete", "Kelly", "Jon", "Paul", "Sally", "Sue"}
managers = {"Kelly", "Jon", "Paul", "Sally", "Sue"}

# using issubset() method (equivalent to managers < staff)
if managers.issubset(staff):
    print("All managers are staff members (using issubset)")

# using issuperset() method (equivalent to staff > managers)
if staff.issuperset(managers):
    print("All managers are staff members (using issuperset)")