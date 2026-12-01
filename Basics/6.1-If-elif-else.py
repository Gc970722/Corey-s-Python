#Comparisons:
# Equal:                  ==
# Not Equal:              !=
# Greater Than:           >
# Less Than:              <
# Greater Than or Equal:  >=
# Less Than or Equal:     <=
# Object Identity:        is   # different from '==', which checks for equality of values, 'is' checks if two variables point to the same object in memory.

# and
# or
# not

# Conditonals
# If statement

language = 'Python'
language = 'Java'

if language == 'Python':
  print(f'You are learning {language}!')  # o/p :- You are learning Python!
elif language == 'Java':
  print(f'You are learning {language}!')  # o/p :- You are learning Java!
else:
  print('No Match!')  # o/p :- No Match!


# and or not operators

user='Admin';
is_logged_in=True;

if user == 'Admin' and is_logged_in:
  print('You are logged in as Admin!')

if user == 'Admin' or is_logged_in:
  print('You are logged in!')  # o/p :- You are logged in!

if not is_logged_in and user != 'Admin':
  print('You are not logged in as Admin!')  # o/p :- You are not logged in as Admin!


#Object Identity

a = [1, 2, 3]
b = [1, 2, 3]
c = b


print(id(a))  # o/p :- 140703123456784  # memory address of a
print(id(b))  # o/p :- 140703123456880  # memory address of b
print(id(c))  # o/p :- 140703123456880  # memory address of c

print(a == b)  # o/p :- True  # because the values of a and b are equal
print(a is b)  # o/p :- False  # because a and b are different objects in memory
print(b is c)  # o/p :- True  # because b and c are the same object in memory
