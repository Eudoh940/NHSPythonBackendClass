# name = "Emmanuel" + " " + "Kwakye"
# message = "welcome to Python programming"
# print(name, message)

# string indexing
# name = "Emmanuel"
# print(name[0])  # prints 'E'
# print(name[2])  # prints 'l'
# print(name[4])  # prints 'n'
# print(name[-1])
# print(name[-8])

#string slicing
# name = "Python"
# print(name[0:2])
# print(name[0:4])
# print(name[2:5])

#string concatenation
# firstName = "Emmanuel"
# lastName = "Kwakye"
# fullName = firstName + " " + lastName
# print(fullName)

# num1 = "10"
# num2 = "5"
# sum = num1 + num2
# print(sum)  # This will print '105' because num1 and num2 are strings, not numbers.

#important string methods
# name = "Emmanuel"
# print(name.upper())  # prints 'EMMANUEL'
# print(name.lower())  # prints 'emmanuel'
# print(name.capitalize())  # prints 'Emmanuel'

# name = "emmanuel kwakye"
# print(name.title())  # prints 'Emmanuel Kwakye'
# print(name.strip())  # removes leading and trailing whitespace
# print(name.replace("emmanuel", "Gentle"))  # replaces 'emmanuel' with 'Gentle'
# print(name.split())  # splits the string into a list of words
# print(name.find("kwakye"))  # returns the index of the first occurrence of 'kwakye'
# print(name.count("e"))  # counts the number of occurrences of 'e'

# email = "  USER@EXAMPLE.COM"
# clean_email = email.strip().lower()
# print(clean_email)  # prints 'user@example.com'


# working with numbers
# addition = 5 + 3
# subtraction = 10 - 4
# multiplication = 6 * 7
# division = 20 / 4
# floor_division = 20 // 3
# print(floor_division)
# modulus = 20 % 3
# print(modulus)
# exponentiation = 2 ** 3
# print(exponentiation)

# PEMDAS (Parentheses, Exponents, Multiplication and Division, Addition and Subtraction) is the order of operations used to evaluate mathematical expressions. It ensures that calculations are performed in a consistent and correct manner.

# result = 2 + 3 * 4
# print(result)  # prints 14, because multiplication is performed before addition

# result = (2 + 3) * 4
# print(result)  # prints 20, because the parentheses change the order of operations

# useful mathematical functions
# print(abs(-20))
# print(round(15.678, 2))
# print(max(10, 20, 30))
# print(min(10, 20, 30))

# math module provides additional maths operations
# import math

# print(math.sqrt(64))
# print(math.ceil(5.2))
# print(math.floor(5.8))

import random
number = random.randint(1, 10)
print(number)