# Tuples
# Tuples are immutable lists, meaning their elements cannot be changed after creation.

#empty tuple
empty_tuple = ()
empty_tuple = tuple()

#list Mutable
nums = [1, 2, 3, 4, 5]
nums2 = nums

nums2[0] = 10
print(nums)  # Output: [10, 2, 3, 4, 5]  # The original list is changed because nums2 is a reference to the same list object.

# tuple Immutable
coordinates = (10, 20)
coordinates2 = coordinates
# coordinates2[0] = 15  # This would raise an error because tuples are immutable.
print(coordinates)  # Output: (10, 20)