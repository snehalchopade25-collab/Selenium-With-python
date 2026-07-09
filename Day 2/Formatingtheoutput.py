#formating the output

#approach 1
name,age,salary='john',25,10000.50
# print(name,age,salary)

#approach 2
# print('name is:',name)
# print('age is:',age)
# print('salary is:',salary)

#approach 3
# print("name is:%s age is:%d salary is:%g" %(name,age,salary)) #%s- string, %d-digit, %g-decimal value

#approach 4 {}
print("name is:{} age is:{} salary is:{}" .format(name,age,salary))
