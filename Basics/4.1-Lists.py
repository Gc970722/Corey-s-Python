# Lists

#empty list
empty_list = []
empty_list = list()

nums=[1, 2, 3, 4, 5]

programming_languages = ['Python', 'Java', 'C', 'JavaScript']
programming_languages2 = ['Ruby', 'Swift']    
programming_languages.append('Go')  # Adding an element to the end of the list
programming_languages.insert(1, 'C++')  # Inserting an element at index
programming_languages.extend(programming_languages2)  # Extending the list with another list

print(programming_languages)
print(programming_languages[0])  # Accessing the first element
print(programming_languages[-1])  # Accessing the last element
print(programming_languages[1:3])  # Slicing the list to get elements from index 1 to 2
print(programming_languages[:3])  # Slicing the list to get elements from the beginning to index 2
print(programming_languages[1:])  # Slicing the list to get elements from index 1 to 3


# programming_languages.insert(0,programming_languages2)  # Inserting a list at index 0

# programming_languages.append(programming_languages2)  # Appending a list to the end of the list

print('-'*50)   # printing a separator line

print(programming_languages.sort())  # Sorting the list in descending order o/p is None because sort() method sorts the list in place and returns None
print(programming_languages)  # Printing the sorted list
print(programming_languages.reverse())  # Reversing the list o/p is None because reverse() method reverses the list in place and returns None
print(programming_languages)  # Printing the reversed list

print(sorted(programming_languages))  # Sorting the list in ascending order and returning a new sorted list
print(list(reversed(programming_languages)))  # Reversing the list and returning a new reversed list

popped_language = programming_languages.pop()  # Removing the last element from the list
print(popped_language)  # Printing the removed element

print(sum(nums))  # Summing the elements of the list
print(max(nums))  # Finding the maximum element in the list
print(min(nums))  # Finding the minimum element in the list
# print(sum(programming_languages))  # Summing the elements of the list of strings will raise an error because sum() function cannot be used with strings

# methods to find elements in a list

print(programming_languages.index('Python'))  # if true returns the index of the first occurrence of the element in the list, else raises a ValueError
print('Python' in programming_languages)  # if true returns True, else returns False


# Iterating through a list
for language in programming_languages:
  print(language)  # printing each element in the list


for index, language in enumerate(programming_languages):
  print(f'Index: {index}, Language: {language}')  # printing the index and element in the list


for index, language in enumerate(programming_languages, start=1):
  print(f'Index: {index}, Language: {language}')  # printing the index and element in the list


programming_languages_string = ', '.join(programming_languages)  # Joining the elements of the list into a string
print(programming_languages_string)  # printing the joined string

new_programming_languages = programming_languages_string.split(',')  # Splitting the string into a list
print(new_programming_languages)  # printing the new list