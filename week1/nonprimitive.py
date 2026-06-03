# # =====================================================================
# # PYTHON NON-PRIMITIVE DATA TYPES (COLLECTIONS)
# # Non-primitive data types store collections of data rather than a 
# # single value (like integers or strings). 
# # The four main types are: Lists, Tuples, Sets, and Dictionaries.
# # =====================================================================

# # ---------------------------------------------------------------------
# # 1. LISTS 
# # Attributes: Ordered, Mutable (changeable), Allows duplicates.
# # Best for: A sequence of items where order matters and data might change.
# # ---------------------------------------------------------------------
# print("--- 1. LISTS EXAMPLE ---")

# # Creating a list using square brackets []
# fruits_list = ["apple", "banana", "cherry", "apple"]  # Notice "apple" is duplicated

# # 1. Accessing items (by index, starting at 0)
# print(f"First fruit: {fruits_list[0]}") 

# # 2. Modifying items (Mutability)
# fruits_list[1] = "blueberry" 

# # 3. Adding items
# fruits_list.append("orange") 

# print(f"Updated List: {fruits_list}")
# print(f"List Length: {len(fruits_list)}\n")


# # ---------------------------------------------------------------------
# # 2. TUPLES
# # Attributes: Ordered, Immutable (UNCHANGEABLE), Allows duplicates.
# # Best for: Data that must not change after creation (e.g., GPS coordinates).
# # ---------------------------------------------------------------------
# print("--- 2. TUPLES EXAMPLE ---")

# # Creating a tuple using parentheses ()
# coordinates_tuple = (40.7128, -74.0060, 40.7128) # Duplicates allowed

# # 1. Accessing items (by index)
# print(f"Latitude: {coordinates_tuple[0]}")

# # 2. Immutability check
# # Un-commenting the line below will cause a TypeError because tuples cannot change!
# # coordinates_tuple[0] = 34.0522 

# print(f"Tuple Data: {coordinates_tuple}\n")


# # ---------------------------------------------------------------------
# # 3. SETS
# # Attributes: Unordered, Unindexed, Mutable, NO DUPLICATES.
# # Best for: Finding unique items or performing math operations like unions.
# # ---------------------------------------------------------------------
# print("--- 3. SETS EXAMPLE ---")

# # Creating a set using curly braces {}
# # Notice we pass duplicate "emails", but Python will automatically remove them.
# emails_set = {"user1@test.com", "user2@test.com", "user1@test.com"} 

# # 1. Adding an item
# emails_set.add("user3@test.com")

# # 2. Accessing items
# # You CANNOT use print(emails_set[0]) because sets have no order/index.
# # Instead, you check for membership or loop through them:
# print(f"Is user2 in set? {'user2@test.com' in emails_set}")

# print(f"Set Data (Duplicates removed): {emails_set}\n")


# # ---------------------------------------------------------------------
# # 4. DICTIONARIES
# # Attributes: Ordered (since Python 3.7), Mutable, Key-Value Pairs, No duplicate keys.
# # Best for: Representing real-world objects with attributes (like a user profile).
# # ---------------------------------------------------------------------
# print("--- 4. DICTIONARIES EXAMPLE ---")

# # Creating a dictionary with key:value pairs inside curly braces {}
# user_dict = {
#     "name": "Alex",
#     "role": "Backend Developer",
#     "years_xp": 3
# }

# # 1. Accessing a value using its key
# print(f"User Name: {user_dict['name']}")

# # 2. Modifying a value
# user_dict["years_xp"] = 4

# # 3. Adding a new key-value pair
# user_dict["language"] = "Python"

# print(f"Updated Dictionary: {user_dict}\n")


# # =====================================================================
# # THE KEY DIFFERENCES SUMMARY
# # =====================================================================
# #  Type       | Syntax | Ordered? | Mutable? | Allows Duplicates?
# # ------------|--------|----------|----------|-------------------
# #  List       |  [ ]   |   Yes    |   Yes    |       Yes
# #  Tuple      |  ( )   |   Yes    |   No     |       Yes
# #  Set        |  { }   |   No     |   Yes    |       No
# #  Dictionary | {k:v}  |   Yes    |   Yes    |  Only Values (Keys unique)
# # =====================================================================
# print("--- QUICK COMPARISON DEMO ---")
# demo_data = ["A", "B", "B"]
# print(f"As a List (Keeps duplicates & order): {list(demo_data)}")
# print(f"As a Set  (Forces unique values):    {set(demo_data)}")


numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# Grabs every 2nd item from the whole list
result_1 = numbers[::2]
print(result_1)  
# Output: [10, 30, 50, 70, 90]

# Grabs every 2nd item between index 1 and 8
result_2 = numbers[1:8:2]
print(result_2)  
# Output: [20, 40, 60, 80]