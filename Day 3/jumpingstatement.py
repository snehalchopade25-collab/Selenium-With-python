#break  continue   used along with conditional and looping statement,
# jumping in loop depends un certain condition

# for i in range(1,10):
#     if i==5:  #break the loop depends upon certain condition. 1,2,3,4,5
#         break
#     print(i)
# print('program exited')


# for i in range(1,10):
#     if i==3 or i==5 or i==7:  #continue the loop depends upon certain condition. skip no 3 5 7, if condition always accept True or false boolean values
#         continue
#     print(i)
# print('program exited')

for i in range(3,7,2): #3-starting point,7-ending point,2-increment by 2
    print(i)
