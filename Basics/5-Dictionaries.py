# Dictionaries

#empty dictionary
empty_dict = {}
empty_dict = dict()

# dictionary with key-value pairs
student = {'name': 'Pavan', 'age': 20, 'grade': 85, 'courses': ['Math', 'Science', 'History']}
print(student)  # o/p :- {'name': 'Pavan', 'age': 20, 'grade': 85, 'courses': ['Math', 'Science', 'History']}

person ={1: 'Pavan', 2:'vallpu'}

print(person)  # o/p :- {1: 'Pavan', 2: 'vallpu'}

print(student['name'])  # o/p :- Pavan  # accessing the value associated with the key 'name'
print(person[1])  # o/p :- Pavan  # accessing the value associated with the key 1


print(student.get('age'))  # o/p :- 20  # accessing the value associated with the key 'age' using get() method

student['phone'] = '123-456-7890'  # adding a new key-value pair to the dictionary  u can also update existing key-value pair using the same syntax

print(student.get('phone', 'Phone number not found'))  # o/p :- 123-456-7890  # accessing the value associated with the key 'phone' using get() method with a default value if no value passed as second argument, it will return None if the key is not found

student.update({'grade': 90, 'email': 'pavan@example.com'})  # updating multiple key-value pairs in the dictionary

print(student)  # o/p :- {'name': 'Pavan', 'age': 20, 'grade': 90, 'courses': ['Math', 'Science', 'History'], 'phone': '123-456-7890', 'email': 'pavan@example.com'}


del student['phone']  # deleting a key-value pair from the dictionary

pop_value = student.pop('email', 'Email not found')  # removing a key-value pair from the dictionary and returning the value associated with the key, if the key is not found, it will return the default value passed as second argument
print(pop_value)  # o/p :- pavan@example.com  # printing the value associated with the key 'email'


print(len(student))  # o/p :- 4  # printing the number of key-value pairs in the dictionary
print(student.keys())  # o/p :- dict_keys(['name', 'age', 'grade', 'courses'])  # printing the keys of the dictionary
print(student.values())  # o/p :- dict_values(['Pavan', 20, 90, ['Math', 'Science', 'History']])  # printing the values of the dictionary
print(student.items())  # o/p :- dict_items([('name', 'Pavan'), ('age', 20), ('grade', 90), ('courses', ['Math', 'Science', 'History'])])  # printing the key-value pairs of the dictionary


# loops through a dictionary

for key, value in student.items():
  print(f'Key: {key}, Value: {value}')  # printing the key and value of each key-value pair in the dictionary


