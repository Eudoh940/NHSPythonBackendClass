# Arithmetic operators
# +, -, /, //, %, **


# Assignment operators - used to assign or update variable values
# Examples:
#     x = 10
#     x += 5 is same as x = x + 5
#     x -= 2 is same as x = x - 2
#     x *= 3 is same as x = x*3
    
# Comparison operators
# == Equal to
# != not Equal to
# >  greater than
# < less than
# >= greater than or equal to
# <= less than or equal to

# age = 18
# print(age >= 18)

# D. Logical operators
# and: both conditions must be True
# or: at least one condition must be True
# not: Reverse a Boolean result.

# And operator
# T and T = T
# T and F = False
# F and T = False
# F and F = False

# Or operator
# T or f = T
# F or T = T
# F or F = False
# T or T = T

# Example:
# age = 12
# has_id = True
# print(age >= 18 and has_id)

# member = 34
# congressVote = True
# print(member <= 20 or congressVote)

# membership operators
# name = "Emmanuel"

# print("man" in name)
# print("John" in name)

# Identity operators
# is and is not check whether two references point to the same object. They are not 
# substitutes for value equality using ==


# If statement
# age = 30
# if age >= 18:
#     print("You are eligible")
    
# If else statement
# age = 7
# if age >= 18:
#     print("You are eligible")
# else:
#     print("You are not eligible")

# there are also elif statements that can be used to check multiple conditions. For example:
# The if-elif-else statement allows you to check multiple conditions in a sequential manner. Here's an example:


age = 68
if age < 18:
    print("You are not eligible")
elif age >= 18 and age < 65:
    print("You are eligible")
else:
    print("You are a senior citizen")
    

score = 75
if score >= 80:
    print("Excellent")
elif score >= 70:
    print("Very Good")
elif score >= 60:
    print("Good")
elif score >= 50:
    print("Pass")
else:
    print("Needs Improvement")


# Nested if statements are also possible, where you can have an if statement inside another if statement. Here's an example:
# age = 25
# has_id = True

# if age >= 18:
#     if has_id:
#         print("Access granted")
#     else:
#         print("Access denied: ID required")
# else:
#     print("Access denied: Age restriction")
    
# Introduction to match-case statement
# The match-case statement is a new feature introduced in Python 3.10 that allows for pattern matching and can be used as an alternative to if-elif-else statements. It provides a more concise and readable way to handle multiple conditions based on the value of a variable.

choice = 1

match choice:
    case 1:
        print("Deposit")
    case 2:
        print("Withdraw")
    case 3:
        print("Check Balance")
    case _:
        print("Invalid choice")
        

# do a nested match-case statement, you can have a match statement inside another match statement. Here's an example: 

choice = "withdraw"
match choice:
    case "deposit":
        print("Deposit selected")
    case "withdraw":
        amount = 100
        match amount:
            case 100:
                print("Withdrawing $100")
            case 200:
                print("Withdrawing $200")
            case _:
                print("Invalid amount")
    case "check_balance":
        print("Checking balance")
    case _:
        print("Invalid choice")
        

# Assignment: Write a Python program that takes a user's age as input and determines if they are a child (under 13), a teenager (13-19), an adult (20-64), or a senior citizen (65 and older). Use if-elif-else statements to implement this logic.

