#example 1: how to create list
from click import clear

# mylist1=[10,20,30,40,50] #List can contain int,float, string data
# mylist2=['apple','banana','cherry']
# mylist3=['apple',10,'banana',20]
# mylist=list()

#
# print(mylist1)
# print(mylist2)
# print(mylist3)
# print(mylist)

#Example 2: accessing ietms from the list

# mylist= ['apple','banana','cherry']# In list every item represent on index number which starts from 0
#
# print(mylist[0])
# print(mylist[1])
# print(mylist[-1])#last items
# print(mylist[-2])#second last item

#example 3: Range o indexes
# mylist= ['apple','banana','cherry','kiwi','mango','watermelom']
#
# print(mylist[2:5])
# print(mylist[:2])
# print(mylist[-4:-1])#reverse count in list from 4th index to 1st index

#example 4: change item value
# mylist= ['apple','banana','cherry']
#
# print(mylist)
#
# mylist[0]='orange'
# print(mylist)
# del mylist[0]
# print(mylist)

#example 5: read the list item using loop statement

# mylist= ['apple','banana','cherry']
# for i in mylist:
#     print(i)

#Example 6: check if the item exit in the list or not
#
# mylist= ['apple','banana','cherry']    #initialization
# if 'apple' in mylist:                  #condition
#     print('apple is in the list')
# else:
#     print('apple is not in the list')


#example 7: List length(Counting number of items in the list)

# mylist= ['apple','banana','cherry']
# print(len(mylist))   #len() is a function

#example 8: add new item into the list append() insert()
# mylist= ['apple','banana','cherry']
# # mylist.append('orange') #append() function new item added at the end of the list
# # print(mylist)
#
# mylist.insert(1,'pear')  # insert() function new item pear added in the middle of the list.
# print(mylist)

#example 9: remove item from the list

# pop() function- remove specific item from the list as per the given index
# mylist= ['apple','banana','cherry'] #0,1,2 index
# mylist.pop(2)
# print(mylist)

#del is a keyword, delete index value 0 from the list.
# del mylist[0]
# print(mylist)

#clear() function- remove all items from the list, list will be empty but mylist variable is available.
# mylist.clear()
# print(mylist)

#example 10: copy list

#list() function-
# mylist1= ['apple','banana','cherry']
# # mylist2=list(mylist1) #List() function is used here to copy one list to other list
# # print(mylist1)
# # print(mylist2)
#
# #copy() function
# mylist2=mylist1.copy()  #copy() function is used here to copy one list to other list
# print(mylist1)
# print(mylist2)

#example 11: Combine/joint list

#using + operator
# List1=['a','b','c']
# List2=[1,2,3]
# List3=List1+List2
# print(List3)

#Using loop statement
# List1=['a','b','c']
# List2=[1,2,3]
# for i in List2:
#     List1.append(i) #append() will add list2 value at the end of list 1
# print(List1)

#using extend() function
List1=['a','b','c']
List2=[1,2,3]
List1.extend(List2) #extend() extend the list 1 by adding new values from list 2
print(List1)

#list comparison
mylist1=(1,2,3)
mylist2=(4,5,6)

if mylist1==mylist2:
    print("mylist1 equals mylist2")

else:
    print("mylist1 does not equal mylist2")
