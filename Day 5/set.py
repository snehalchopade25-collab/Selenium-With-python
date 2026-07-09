#example 1: create set
# myset= {'apple', 'banana', 'mango'}
# print(myset) #{'banana', 'apple', 'mango'} whichever order it is tored output will be in different unordered.

#example 2: access items from set - only from loop we can access
# myset= {'apple', 'banana', 'mango'}
# for i in myset:
#     print(i)

#example 3: item exist in set or not
# myset= {'apple', 'banana', 'mango'}
#
# print('banana' in myset) #True

#example 4: adding items to set
#add() - single item canbe added by using this function
# update() -  multiple items can be added by using this function

# myset = {'apple', 'banana', 'mango'}
# # myset.add('orange') #as it is unordered index will not work here
# # print(myset)
#
# myset.update(['cherry','grapes'])
# print(myset)
#

#example 5: find no of item form the list
# myset = {'apple', 'banana', 'mango'}
# print(len(myset))

#example 6: to remove items from the set
#Remove()
#discard()

# myset = {'apple', 'banana', 'mango'}
# # myset.remove('banana')
# # print(myset)
# # myset.remove('ABC') #KeyError: 'ABC' throws because ABC item  not present in set which we are trying to remove here.
# # print(myset)
#
# # myset.discard('mango')
# # print(myset)
# myset.discard('ABC') #this will not throw any error  while ABC items is not present in set which we are trying to discard here.
# print(myset)

#example 7: clear all items from set
#clear()
# myset = {'apple', 'banana', 'mango'}
# # myset.clear()
# # print(myset) #set() empty set given items removed but variable is still present
# del myset    #NameError: name 'myset' is not defined - error throw because set is deleted here.
# print(myset)

#example 8: join/combine 2 sets -  union() function  update ()
set1 = {'a', 'b', 'c'}
set2 = {'1', '2', '3'}
# set3= set1.union(set2)
# print(set3)

set1.update(set2)
print(set1)
