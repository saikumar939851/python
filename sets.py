nums = {1, 2, 3, 2, 1}      # sets use curly brackets
print(nums)                 # duplicates are removed

nums.add(4)                 # add a new value
print(nums)

other = {3, 4, 5}
print(nums & other)         # common values (intersection)
print(nums | other)         # all values (union)