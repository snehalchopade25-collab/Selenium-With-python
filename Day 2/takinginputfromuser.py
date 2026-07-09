# num1=input("enter first number")
# num2=input("enter second number")
#if input is given from console is always considered as string in python

# print(type(num1))
# print(type(num2))
# print(num1+num2) #output 100200

#approach 1

num1=int(input("enter first number"))
num2=int(input("enter second number"))

print(type(num1))
print(type(num2))

#print(num1+num2)  #output 100+200=300

#approach 2
print(int(num1)+int(num2))#output 100+200=300

#approach 3

print(float(num1)+float(num2))#output 100.00+200.00=300
