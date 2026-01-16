# introducing lists

#task: slice first four prime numbers
primes = [2, 3, 5, 7, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
first_four = primes[0:4]
print(first_four)

# task: insert two names before final name
names = ["Terry", "John", "Michael", "Eric", "Terry", "Graham"]
names[-1:-1] = ["Bill", "Tim"]
print(names)

# task: what would nums list contain?
nums = [1, 2, 3] * 5
print(nums)