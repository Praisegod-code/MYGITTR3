# # name="Ada"
# # age=22 # wrong indentation
# # if age>18:
# #     print("Adult") # missing indent
# # else:
# #     print("baby")
    
#  fruits = ["apple", "banana", "cherry"]
# # # Access (index starts at 0)
# # print fruits[0]) # apple
# # print(fruits[-1]) # cherry ← negative index counts from end
# # # Modify
# # fruits[1] = "blueberry" # replace
# # fruits.append("orange") # add to end
#  fruits.insert(0, "mango") # insert at position 0
# # fruits.remove("apple") # remove by value
# # popped = fruits.pop() # remove and return last item
# # # Slicing — [start:stop] — stop is excluded
# # numbers = [10, 20, 30, 40, 50]
# # print(numbers[1:4]) # [20, 30, 40]
# # print(numbers[::-1]) # [50, 40, 30, 20, 10] ← reversed
# # # Useful methods
# # numbers.sort() # sort ascending in-place
# # numbers.reverse() # reverse in-place
# # length = len(numbers) # count items

list = [1,4,5,7, 18,100,57,13,50]
list.pop()
print(list)

list.sort()
print(list)

# list.insert(2,25)
# print(list)

# list.remove(13)
# print(list)