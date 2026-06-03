#set is unordered and it is mutable
fruit = {'apple','mango','plum'}
number = {1,2,3,4,5,6,7,8,9}

#adds items to a set
fruit.add('kiwi')
print(fruit)
number.add(0)
print(number)

#update
fruit.update('lime')
print(fruit)
number.update(2)
print(number)