#example 1: create function

# def myfun():    #define/declare
#     print("hello world")

# myfun()    #call the function

# #example 2:
# def myfun2(name):  #name here is argument/parameter
#      print("hello", name)
#
# myfun2('Agastya')  #argument/parameter value here is Agastya

#example 3:
# def cal(a,b):
#     return (a+b)  #if function is returning some value we need to stored it in variable.
#method 1
# sum= cal(10,20)
# print(sum)
#method 2
# print(cal(10,20))

#example 4:
# def fun():
#     return  #None value returned as no value return by default none returned
# print(fun())

# def fun():
#    i=10  #None value returned as no value return by default none returned
# print(fun())

#example 5:
# def cal(a, b):
#         print(a+b)  #print sum of a+b
# cal(10,20)


def cal(a, b):
    return(a + b) #sum will be done a+b but i will be not print, we need to save addition in some other variable.

cal(10, 20)

