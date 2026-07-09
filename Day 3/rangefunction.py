#range: print values between the range, always use list function with range function,
# individua range function dont print any values.
print(list(range(10))) #list is function which can print values in given range.

print(list(range(5,10))) #5-starting point,10-ending point (n-1)

print(list(range(1,10,2))) #1-starting point,10-ending point , 2-increment by 2, print only odd no.

print(list(range(2,10,2))) #1-starting point,10-ending point , 2-increment by 2, print only even no.
print(list(range(10,1,-1))) #10-starting point,1-ending point , -1: decrement by 1, print descending values from 10 to 1
print(list(range(-10,-5))) #-10-starting point,-5-ending point.(n-1)
print(list(range(-10,-5,2))) #-10-starting point,-5-ending point,2-increment by 2, print only even no.
