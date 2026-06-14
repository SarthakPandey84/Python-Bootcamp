#Python supports several built-in data types that allow you to store and manipulate different kinds of data.
#Here are some of the most commonly used data types in Python:
# 1. Numeric Types:
#    - int: Represents integer values (e.g., 10, -5, 0).
#    - float: Represents floating-point numbers (e.g., 3.14, -0.001).
# 2. String Type:
#    - str: Represents a sequence of characters (e.g., "Hello, World!").
# 3. Boolean Type:
#    - bool: Represents a value that can be either True or False.
# 4. List Type:
#    - list: Represents an ordered collection of items (e.g., [1, 2, 3], ["apple", "banana", "cherry"]).
# 5. Tuple Type:
#    - tuple: Represents an ordered, immutable collection of items (e.g., (1, 2, 3), ("apple", "banana", "cherry")).
# 6. Dictionary Type:
#    - dict: Represents a collection of key-value pairs (e.g., {"name": "Alice", "age": 30}).
# 7. Set Type:
#    - set: Represents an unordered collection of unique items (e.g., {1, 2, 3}, {"apple", "banana", "cherry"}).
# 8. None Type:
#    - None: Represents the absence of a value or a null value (e.g., None).


age = 20                # integer variable
print(age)
print(type(age))        # Output: <class 'int'>


name = "Harry"          # string variable
print(name)
print(type(name))       # Output: <class 'str'>


cgpa = 7.6              # float variable
print(cgpa)
print(type(cgpa))       # Output: <class 'float'>


amLearning = True       # boolean variable (can be either True or False)
print(amLearning)
print(type(amLearning)) # Output: <class 'bool'>


fruits = ["apple", "banana", "cherry"]  # list variable
print(fruits)
print(type(fruits))                     # Output: <class 'list'>


coordinates = (10, 20)                  # tuple variable
print(coordinates)
print(type(coordinates))                # Output: <class 'tuple'>


person = {"name": "Alice", "age": 30}   # dictionary variable
print(person)
print(type(person))                     # Output: <class 'dict'>


unique_numbers = {1, 2, 3}              # set variable
print(unique_numbers)
print(type(unique_numbers))             # Output: <class 'set'>


nothing = None                          # None variable
print(nothing)
print(type(nothing))                    # Output: <class 'NoneType'>
