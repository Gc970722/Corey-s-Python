message = "Hello, World!"

# print(len(message))
print(message[0:6])   # slicing the string to get "Hello,"
print(message.lower())   # converting the string to lowercase
print(message.upper())   # converting the string to uppercase
print(message.count('Hello'))   # counting the occurrences of 'Hello' in the string
print(message.find('World'))   # finding the index of 'World' in the string

new_message = message.replace('World', 'Universe')   # replacing 'World' with 'Universe'
print(new_message)   # printing the new message

#concatenation
greeting = "Hello"
name = "Pavan"
message3 = greeting + ", " + name + "!"   # concatenating strings
print(message3)   # printing the concatenated message

message4 = '{},{}. Welcome to the world of Python!'.format(greeting, name)   # using format method for string formatting
print(message4)   # printing the formatted message

message5 = f'{greeting}, {name.upper()}. Welcome to the world of Python!'   # using f-string for string formatting
print(message5)   # printing the f-string formatted message

print(help(str))   # printing the help documentation for string methods
print('*'*50)   # printing a separator line
print(dir(str))   # printing the list of all attributes and methods of the string class