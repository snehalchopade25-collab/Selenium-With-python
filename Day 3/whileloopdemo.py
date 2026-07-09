#while loop

# #print 1....10 numbers
# i=1  #initialization
# while i<=10:  #condition - true #1 2 3 4 5 6 7 8 9 10 false
#     print(i, 'Hello')  #1 2 3 4 5 6  7 8 9 10 as condition i<=0 false it will not print value 11.
#     i=i+1   #incrementation  current value  2 3 4 5 6 7 8 9 10 11
# print("Done") #if intendation (space) given it will part of loop it will execute multiple times

#print 1...10 in descending order(10,9,8,7,6,5,4,3,2,1)

i=10
while i>=1:  #True condition- 10 9 8 7 6 5 4 3 2 1  false condition 0
    print(i) #10 9 8 7 6 5 4 3 2 1 dont print value 0 as condition false
    i=i-1    #9 8 7 6 5 4 3 2 1 0
print('done')
