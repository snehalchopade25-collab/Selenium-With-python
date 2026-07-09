#example 1: Create Dictionary  key and value pair
# mydict = { 1:'a', 2:'b', 3: 'c'}
# print(mydict)  # its indexed, unordered.

#example 2: access item in the dictionary
#
# mydict={
#        'brand':'Hyundai',
#         'model':'i10',
#          'year': '2021'}
# print(mydict['brand']) #using key
# print(mydict.get('model')) #using get() function

#example 3: change values in the dictionary

# mydict={
#        'brand':'Hyundai',
#         'model':'i10',
#          'year': '2021'
# }
#
# mydict['year']=2022  #using key 'year'
# print(mydict)

#example 5: reading items from dictionary using loop

# mydict={
#        'brand':'Hyundai',
#         'model':'i10',
#          'year': '2021'
# }

# for i in mydict:
#     print(i)  # pints only keys from dictionary because i is only one variable

# for i in mydict:
#     print(mydict[i])   # this will print only value from dictionary

# for i in mydict.values(): # this will print only value from dictionary
#     print(i)

#
# for x,y in mydict.items():  #this will print item(key-x,value-y) key and values x,y is variable here.
#     print(x,y)

#example 5: check key is exist in dictionary or not
mydict={
       'brand':'Hyundai',
        'model':'i10',
         'year': '2021'
}
#method 1:

# if 'brand' in mydict:
#     print('exist')
# else:
#     print('not exist')

#method 2:

# print('models' in mydict) #True/False

#example 6: find total number of items in dictionary
# mydict={
#        'brand':'Hyundai',
#         'model':'i10',
#          'year': '2021'
# }
#
# print(len(mydict))  #len() function used

#example 7: adding items to dictionary

# mydict={
#        'brand':'Hyundai',
#         'model':'i10',
#          'year': '2021'
# }
#
# mydict['color']='red'
# print(mydict) #4 items

#example 8: remove item from dictionary key and value both will get removed pop() function

# mydict={
#        'brand':'Hyundai',
#         'model':'i10',
#          'year': '2021'
# }

# mydict.pop('year') #pop() function to remove year key and value
# print(mydict)

# del mydict['year'] #del keyword is used to remove year key and value
# print(mydict)

#delete dictionary and its items
# del mydict   #NameError: name 'mydict' is not defined. Did you mean: 'dict'? because dictionary is deleted here
# print(mydict)

#clear keys and values using clear() function

# mydict.clear()  # {} keys and values got cleared here by using clear() function
# print(mydict)

#example 9: copy one dictionary to another dictionary

mydict1={
       'brand':'Hyundai',
        'model':'i10',
         'year': '2021'
}
#without using copy() function
# mydict2=mydict1
# print(mydict2)

#by using copy() function
mydict2=mydict1.copy()
print(mydict2)


