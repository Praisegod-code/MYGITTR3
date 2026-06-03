# # set_1 = {2,4,1,6,8}

# # print(set_1)


# # #string operations

# # name = 'ayo bbinu'
# # name2 = '            Gakn Nal        '
# # strip = name2.strip()
# # print(name.upper())
# # print(name.capitalize())
# # print(name.lower())
# # print(len(name2))
# # print(len(name))
# # print(name2.strip())
# # print(len(strip))
# # print(name2.split())
# # print(name.title())

# name = '             chinwe bright               '
# strip = name.strip()

# print(len(name))
# print(name.strip())
# print(len(strip))


#LIST
# fruits = ['apple', 'banana', 'cherry','mango', 'pawpaw']
#numbers = [1, 2, 3, 4, 5,6]
# acessing index starts from 0
# print(fruits [0])
# print(fruits [1])
# print(fruits [-1])

#slicing (in indexin, we have start; where you want to start 
# # the sliing included, end is where we want to stop exluded, step is how you want to move)
# start (Where you begin)The index number of the very first item you want to grab.
# (Remember, Python starts counting at 0).

# end (Where you stop — but don't take): The index number where you want to cut off. Crucial rule:
# Python stops just before this index. It does not include the item at the end position.
# step (How you walk): The stride or pace. A step of 1 means take every item. 
# A step of 2 means skip an item and take every second one. A step of 3 means take every third one, and so on.
# print(fruits[3:]) 
# #print(fruits[2:5])
# print (numbers[3:5])
# print(numbers [5:1:-1])
# print(numbers[3:5:1])
# print(numbers[-2:2:-1])

#[start:end:step]

# numbers = [1, 2, 3, 4, 5,6]
# print(numbers[3:1:-1])
# #index 3 is the start poinnt, so the number is included
# # counting positively, index 1  (2) is the ending point, so its not included
# # the print will start from index 3 (4) and move backwards to index 1 (2) but not include it, 
# # so the output will be it will print 3 just right after it [4,3]
# print(numbers[4:1:-2])


fruits = ['apple', 'banana', 'cherry','mango', 'pawpaw']
fruits.append('orange')
print(fruits) 