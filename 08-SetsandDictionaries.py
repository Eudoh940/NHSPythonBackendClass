# A set is an unordered collection of unique elements. Sets are useful for storing distinct items and performing operations like union, intersection, and difference. You can create a set using curly braces {} or the set() constructor.

# A set does not allow duplicate elements, and the order of elements is not guaranteed. You can add elements to a set using the add() method and remove elements using the remove() or discard() methods.

# Creating a set
my_set = {1, 2, 3, 3, 4, 4, 5}
print(my_set)  # Output: {1, 2, 3, 4, 5}

skills = {"Python", "Java", "C++", "Python"}  # Duplicate "Python" will be ignored
print(skills)  # Output: {'Python', 'Java', 'C++'}

# Adding and removing set elements
skills.add("JavaScript")
print(skills)  # Output: {'Python', 'Java', 'C++', 'JavaScript'}
skills.add("Excel")  # Raises KeyError if the element is not found
print(skills)  # Output: {'Python', 'Java', 'C++', 'JavaScript', 'Excel'}
skills.remove("C++")  # Raises KeyError if the element is not found
skills.discard("Java")  # Does not raise an error if the element is not found
print(skills)  # Output: {'Python', 'JavaScript', 'Excel'}

#set operations