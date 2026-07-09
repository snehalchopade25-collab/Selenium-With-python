#example 1: creating tuple
# mytuple=(1,2,3)
# print(mytuple)

#example 2: access tuple items -index concept start from 0
# mytuple=('apple','banana','mango')
# print(mytuple[1])
# print(mytuple[-1]) #start counting index from reverse, hence mango will be the output

#example 3: range of the indexes
# mytuple=('apple','banana','mango', 'kiwi', 'pear')
# print(mytuple[1:4])
# print(mytuple[-4:-1])

#example 4: changing tuple items/values- immutable-cant changed
#but there is a work around
#tuple---->make it list then change it---->again convert it into tuple

# mytuple=('apple','banana','mango')
# mylist=list(mytuple) #list() function here used to convert tuple into list
# mylist[1]='orange'
# mytuple=tuple(mylist)
# print(mytuple)

#example 5: reading tuple items using loop
# mytuple=('apple','banana','mango')
# for i in mytuple:
#     print(i)

#example 6: check if item exist in tuple

# mytuple=('apple','banana','mango')
# if 'banana' in mytuple:
#     print('Yes, its present')
# else:
#     print('Not present')

#example 7: Tuple length -counting items in tuple
# mytuple=('apple','banana','mango')
# print(len(mytuple))

#example 8: add items to the tuple- immutable- not possible--TypeError will throw

# mytuple=('apple','banana','mango')
# mytuple[0]='orange'
# print(mytuple)

#TypeError: 'tuple' object does not support item assignment

#example 9: copy the tuple - yes we can do copy, but changing values not possible
# mytuple1=('apple','banana','mango')
# mytuple2=mytuple1
# print(mytuple1)
# print(mytuple2)

#example 10: removing items from tuple- immutable
# mytuple=('apple','banana','mango')
# mytuple.remove(1)
# print(mytuple)
#AttributeError: 'tuple' object has no attribute 'remove'

# del mytuple #we already deleted here hence it will give NameError
# print(mytuple)

#NameError: name 'mytuple' is not defined. Did you mean: 'tuple'?

#example 11: Join/combine tuple
tuple1=(1,2,3)
tuple2=(4,5,6)
tuple3= tuple1+tuple2
print(tuple3)


#example 12: tuple comparison
tuple1=(1,2,3)
tuple2=(4,5,6)

if tuple1==tuple2:
    print("Tuple 1 equals Tuple 2")

else:
    print("Tuple 1 does not equal Tuple 2")

