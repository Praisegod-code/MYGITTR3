my_library = {
'Title': 'Second Class Citizen',
'Author': 'Buchi Emecheta',
'Year' : '2002',
'Price' : '$20',
'in_stock':True
}

print(my_library['Title'])
print(my_library['Author'])
print(my_library['Year'])
print(my_library['Price'])
print(my_library['in_stock'])


# 3. Update the price
my_library['Price'] = '$17'
print(f"Updated Price: {my_library['Price']}")



my_library['in_stock'] = True
print(my_library)

# Print the author. Update the price. Add "in_stock": True.
#Print all key–value pairs