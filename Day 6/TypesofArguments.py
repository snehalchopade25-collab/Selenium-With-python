#Arguments/parameters: 2 types of Arguments/parameters, we can pass to the function.
# Positional arguments
# keywords arguments.

#example 1: Positional arguments
# def func(i,j):
#     print(i,j)
#
# # func(10,20) #Positional arguments
#
# func(j=20,i=10)  #keyword arguments- assign 20 to j value and 10 value to i value means specify variable along with value, it is keyword arguments.

#example 2: default value assigned to positional arguments

# def func(i,j=10):
#     print(i,j)
#
# func(100,200)  #100 200 print j=200, j=10 value override here.
# func(100)  #100 10 print default value of j=10 from function to the positional arguments

#example 3: keywords arguments
# def greetings(name,greeting):
#     print(greeting,"    "+ name)
# greetings(name="James", greeting="hello") #hello     James
# greetings(greeting="hello", name="James") #hello     James, order is not imp here.

#example 4: mix positional and keyword arguments
# def student(A,B,C):
#     print(A,B,C)
# student(10,20,30) #positional parameters
# student(A=10,B=20,C=30) #keyword parameters
# student(B=20,A=10,C=30) #keyword parameters/order is not imp
# student(10,20,C=30) #combination of positional and keyword arguments
# student(10,B=20,C=30) #combination of positional and keyword arguments
# #student(10,B=20,30)  #SyntaxError: positional argument follows keyword argument it means positional argument must appear before any keyword arguments
# student(10,30,B=20)  #TypeError: student() got multiple values for argument 'B' logical error

#example 5:
def largest(a,b):
    if a>b:
        return a,b
    else:
        return b,a
# print(largest(100,200))  #(200, 100)
# print(largest(20,10))  #(20, 10)

res=largest(10,20)
print(res)
print(type(res)) #Tuple() collection
