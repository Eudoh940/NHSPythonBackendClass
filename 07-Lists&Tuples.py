# what are data structures?
# Data structures are specialized formats for organizing, processing, and storing data in a computer so that it can be accessed and modified efficiently. They provide a way to manage large amounts of data for various applications, such as databases, operating systems, and algorithms. Common types of data structures include: lists, tuples, sets, and dictionaries.

# lists
# Lists are ordered collections of items that can be of any data type. They are mutable, meaning that you can change their contents after they are created. Lists are defined using square brackets [] and can contain duplicate elements.
# Example of a list:
# my_list = [1, 2, 3, 4, 5]
# employees = ["Alice", "Bob", "Charlie", "David"]
# print(my_list)
# print(employees)

# A list can contain elements of different data types, including other lists. You can access elements in a list using their index, which starts at 0. Lists support various operations such as adding, removing, and modifying elements.
# details = [1, "Alice", 3.14, True, [1, 2, 3]]
# print(details[0])  # Output: 1
# print(details[1])  # Output: Alice
# print(details[2])  # Output: 3.14
# print(details[3])  # Output: True
# print(details[4])  # Output: [1, 2, 3]
# print(details[4][1])  # Output: 2


# adding items to our list
# You can add items to a list using the append() method, which adds an item to the end of the list, or the insert() method, which allows you to specify the index at which to add the item.
# my_list = [1, 2, 3]
# my_list.append(4)  # Adds 4 to the end of the list
# print(my_list)  # Output: [1, 2, 3, 4]
# my_list.insert(1, 1.5)  # Inserts 1.5 at index 1
# print(my_list)  # Output: [1, 1.5, 2, 3, 4]

# removing items from our list
# You can remove items from a list using the remove() method, which removes the first occurrence of a specified value, or the pop() method, which removes an item at a specified index (or the last item if no index is provided).
# my_list.remove(1.5)  # Removes the first occurrence of 1.5
# print(my_list)  # Output: [1, 2, 3, 4]
# my_list.pop(2)  # Removes the item at index 2 (which is 3)
# print(my_list)  # Output: [1, 2, 4]

# del my_list[0]  # Deletes the item at index 0 (which is 1)
# print(my_list)  # Output: [2, 4]

# my_list.clear()  # Removes all items from the list
# print(my_list)  # Output: []

# Sorting a list
# You can sort a list using the sort() method, which sorts the list in place, or the sorted() function, which returns a new sorted list without modifying the original list.
# scores = [3, 1, 4, 2]
# scores.sort()
# print(scores)  # Output: [1, 2, 3, 4]
# For descending order, you can use the reverse parameter:
# scores.sort(reverse=True)
# print(scores)  # Output: [4, 3, 2, 1]

# Looping through a list
# You can loop through a list using a for loop. This allows you to access each item in the list one by one.
# products = ["Laptop", "Smartphone", "Tablet"]
# for product in products:
#     print(product)
    
# numbers = [1, 2, 3, 4, 5]
# squares = [number ** 2 for number in numbers]  # List comprehension to create a list of squares
# print(squares)  # Output: [1, 4, 9, 16, 25]

# Tuples
# A tuple is similar to a list, but it is immutable, meaning its elements cannot be changed after creation.
my_tuple = (1, 2, 3)
print(my_tuple[0])  # Output: 1
print(my_tuple[1])  # Output: 2
print(my_tuple[2])  # Output: 3

# Tuples are defined using parentheses () and can contain elements of different data types, including other tuples. You can access elements in a tuple using their index, just like with lists. However, since tuples are immutable, you cannot add, remove, or modify elements after the tuple is created.

# Tuples are useful for representing fixed collections of items, such as coordinates (x, y), RGB color values (red, green, blue), or any other data that should not change throughout the program.

employee = ("Alice", 30, "Engineer")
name, age, position = employee  # Unpacking the tuple into separate variables
print(name)  # Output: Alice
print(age)  # Output: 30
print(position)  # Output: Engineer
