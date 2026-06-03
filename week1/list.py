 #FUNCTIONS ON A LIST DATA TYPE
 #APPEND adds an item to the end of the list
fruits = ['apple','orange','banana', 'apple']
numbers = [1, 3, 2, 6, 5,4]
 
fruits.append('plum')
print(fruits)

# #insert adds an item to a speific position
fruits.insert(2,'kiwi')
print(fruits)

# #remove removes an item from the list by value(like by the name of the item)
fruits.remove('orange')
print(fruits)

#pop removes an item from the list by index (like by the position of the item)
fruits.pop(1)
print(fruits)
#without an index, pop removes the last item on the list
fruits.pop()
print(fruits)

#extend adds multiple items from another list
fruits.extend(['grape','melon'])
print(fruits)

#count counts how many times an item appears in the list
print(fruits.count('apple'))

# index returns the the position of an item in the list
#fruits.index('banana')

#sort arranges items in order
fruits.sort()
print(fruits)

numbers.sort()
print(numbers)

#reverse reverses the order
numbers.reverse()
print(numbers)

#len returns the number of items on the list
print(len(fruits))
print(len(numbers))

#slicing . starts at the index and stop before the index
print(fruits[-4:])
print(fruits[3::-1])
#print(fruits[3::-1]) to index backward

