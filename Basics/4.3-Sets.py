
# Sets

#empty set
empty_set = {} # This creates an empty dictionary, not a set. To create an empty set, use the set() constructor.
empty_set = set()
empty_set.add(1)  # Adding an element to the set
empty_set.add(2)
print(type(empty_set))  # o/p :- <class 'set'>
print(empty_set)  # o/p :- {1, 2}  # order of elements may vary because sets are unordered collections  


cs_courses = {'Network', 'Databases', 'algorithms', 'Machine Learning', 'artificial Intelligence'}
other_courses = {'Databases', 'Machine Learning', 'Cloud Computing', 'Network'}
print(cs_courses)   # o/p :- order of elements may vary because sets are unordered collections
print('Network' in cs_courses)   # o/p :- True

print(cs_courses.intersection(other_courses))  # o/p :- {'Network', 'Databases', 'Machine Learning'}  # Elements common to both sets
print(cs_courses.union(other_courses))  # o/p :- {'Network', 'Databases', 'algorithms', 'Machine Learning', 'artificial Intelligence', 'Cloud Computing'}  # All elements from both sets
print(cs_courses.difference(other_courses))  # o/p :- {'algorithms', 'artificial Intelligence'}  # Elements in cs_courses but not in other_courses