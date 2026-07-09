#variable contain and hold some data
#example 1: create global variable
# global_var=20  #global variable outside function
#
#
# def fun():
#
#     local_var=10 #local variable inside function
#     print(local_var) #only within the function
#     print(global_var) #can access everwhere

# fun()

# print(local_var)  #NameError: name 'local_var' is not defined. Did you mean: 'global_var? ---local variable can access inside function only.
# print(global_var)  #global_var can access /inside the function

#example 2:
# xy=100 #global var
# def cool():
#     xy=200
#     print(xy)
# cool()  #take value from local variable only, will take value from inside function.
#
# print(xy)  # #take value from global variable only, will take value from outside/inside function.

#example 3: using global variable in local variable and update value
# xy=100 #global var
# def cool():
#     global xy
#     xy=200 #xy here change to lobal variable from global variable
#     print(xy)
# cool()  #200
# print(xy)  #global variable value changed here from 100 to 200

#example 4:
# x=100 #global var
# def cool():
#     global x
#     x=500  #x here change to local variable from global variable
#     print(x)
# cool()  #500
# print(x) #500

#example 5: without initializing global var outside the function still we can access and initialize global va inside the function.

def cool():
     global x  #global here is keyword which specify here x is global variable
     x = 5
     print(x)

cool()
