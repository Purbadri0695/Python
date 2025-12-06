d = {} # Empty Dictionary
marks = {
    "Harry" : 100,
    "Shubham" : 56,
    "Rohan": 23,
    0: "Harry"
    }

print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"Harry": 99, "Renuka": 100})
print(marks)

print(marks.get("Harry")) # Prints None
print(marks["Harry"]) # Returns an error



# Creating a sample dictionary
my_dict = {'name': 'Alice', 'age': 25, 'city': 'New York'}

# 1. get() – Returns the value for the specified key if key is in dictionary
print(my_dict.get('name'))  # Output: Alice
print(my_dict.get('gender', 'Not Found'))  # Output: Not Found

# 2. keys() – Returns a view object of all the keys
print(my_dict.keys())  # Output: dict_keys(['name', 'age', 'city'])

# 3. values() – Returns a view object of all the values
print(my_dict.values())  # Output: dict_values(['Alice', 25, 'New York'])

# 4. items() – Returns a view object of key-value pairs
print(my_dict.items())  # Output: dict_items([('name', 'Alice'), ('age', 25), ('city', 'New York')])

# 5. update() – Updates the dictionary with elements from another dictionary
my_dict.update({'age': 26, 'gender': 'Female'})
print(my_dict)  # Output: {'name': 'Alice', 'age': 26, 'city': 'New York', 'gender': 'Female'}

# 6. pop() – Removes the specified key and returns the value
removed_value = my_dict.pop('city')
print(removed_value)  # Output: New York
print(my_dict)  # Output: {'name': 'Alice', 'age': 26, 'gender': 'Female'}

# 7. popitem() – Removes and returns the last inserted key-value pair
last_item = my_dict.popitem()
print(last_item)  # Output: ('gender', 'Female')
print(my_dict)  # Output: {'name': 'Alice', 'age': 26}

# 8. clear() – Removes all items from the dictionary
my_dict.clear()
print(my_dict)  # Output: {}

# Re-creating dictionary for more methods
my_dict = {'a': 1, 'b': 2}

# 9. setdefault() – Returns the value of a key; if key is not present, inserts it with a specified value
my_dict.setdefault('c', 3)
print(my_dict)  # Output: {'a': 1, 'b': 2, 'c': 3}
my_dict.setdefault('a', 100)  # 'a' exists, so value doesn't change
print(my_dict)  # Output: {'a': 1, 'b': 2, 'c': 3}

# 10. copy() – Returns a shallow copy of the dictionary
copy_dict = my_dict.copy()
print(copy_dict)  # Output: {'a': 1, 'b': 2, 'c': 3}
