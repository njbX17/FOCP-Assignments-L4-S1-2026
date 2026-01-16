# task: experiment with single element tuples

# empty tuple
empty = ()
print(f"empty type: {type(empty)}")

# correct single element tuple (with trailing comma)
the_one = "Neo",
print(f"the_one type: {type(the_one)}")

# incorrect - this creates a string, not a tuple
the_one_wrong = ("Neo")
print(f"the_one_wrong type: {type(the_one_wrong)}")

# better practice: use parentheses with trailing comma
the_one_better = ("Neo",)
print(f"the_one_better type: {type(the_one_better)}")