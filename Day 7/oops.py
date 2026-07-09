#example 1: How to create class and object

# class myclass:   #class
#     def myfunc(self):  #method: function inside class is a method, it take default argumeent/parameter here self.
#         pass
#     def display(self,name):
#         print(name)
# mc1=myclass() #create object
# mc1.myfunc()  #access instance method by using object
# mc1.display('scott')  #access instance method by using object

#example 2: Call instance method by object and static method by class
# class myclass1:
#     def m1(self):  #method 1- m1 but its instance method can access by object
#         print('Instance Method')
#     @staticmethod   #create static method
#     def m2(self,num): #method 2- m2 but its static method can access by class
#         print(self,num)
# mc=myclass1() #created object stored in variable mc
# mc.m1()  #instance method called my object -
# myclass1.m2(100,200)  #static method called by class

#example 3: declare variable in class - Global and local variable, class variable
# class myclass: #class contain variables and methods
#     a,b=10,20 #class variable- created inside the class
#     def add(self): #self default keyword representing class always.
#         print(self.a+self.b) #To access class variable inside the method use self keyword.
#     def multiplication(self):
#         print(self.a*self.b)
#
# mc=myclass() #object for instance method
# mc.add() #30
# mc.multiplication() #200

#EXAMPLE 4:
# i,j=15,25 #global variable
# class myclass:
#  a,b=10,20 #class variables
#
#  def add(self, x, y):  # x,y local variables
#      print(x + y)  # x,y local variables
#      print(self.a + self.b)  # class variables can access with self keyword.
#      print(i + j)  # i,j glabal variables can access everywhere.
#
#
# mc=myclass()
# mc.add(100, 200)
#
# print(mc.a)
# print(mc.b)

#example 5:
# a,b=15,25  #global variable
# class myclass:
#      a,b=10,20 #class variable
#      def add(self, a, b):
#          print(a + b)  # local vaiables
#          print(self.a + self.b)  # class variables
#          print(globals()['a'] + globals()['b'])
#
# mc=myclass()
# mc.add(100,200)
#

#example 6: one class can have multiple objects
# class myclass:
#     def display(self):
#       print('This is display method')
#
#
#
#
# myobj = myclass()
# myobj.display()
#
# obj2 = myclass()
# obj2.display()


#example 7: how to use the constructor
# class myclass:
#     def __init__(self):
#       print('this is constructor')
#     def m1(self):
#       print('this is m1')
#     def m2(self,x,y):
#        print(x+y)
#
#
# mc=myclass() #object created , this call/invoke constructor itself
# mc.m1()  #method need to call by using object
# print(mc.m2(10,20))

#example 8:
# class Myclass:
#
#     name='john'  #class variable
#     def __init__(self,name):  #constructor/local variable
#         print(name)  #print constructor/local variable
#         print(self.name) #print class variable
#
# mc=Myclass('scott') #here consturctor invoke/called automatically while creating object and passing parameter to the constructor.

#example 9: create EMP class, inside it create one constructor, and pass 3 parameter, eid,ename,sal
#display: print eid, ename & sal

# class Emp:
#
#     def __init__(self,eid,ename,sal):
#         self.eid=eid  #class variable defined by self keyword.
#         self.ename=ename #class variable defined by self keyword.
#         self.sal=sal  #class variable defined by self keyword.
#     def display(self): #function called by object e1
#         print(self.eid,self.ename,self.sal)
#
# e1=Emp(1,'John',10000)  #object
# e2=Emp(2,'Michael',20000)
# e1.display()  #function called by object e1
# e2.display()  #function called by object e2

#example 10: create Emp, construtor 1= eid, ename, sal constructor 2= print eid,ename,sal

class EMP:
    def __init__(self,eid,ename,sal):
        self.eid=eid  #class variable defined by self keyword.
        self.ename=ename #class variable defined by self keyword.
        self.sal=sal  #class variable defined by self keyword.
    def __str__(self): #constructor print string data
        return(self.name)

e1=EMP(1,'John',10000)  #object
print(e1)


