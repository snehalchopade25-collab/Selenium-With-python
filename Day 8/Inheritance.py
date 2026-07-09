#example 1:

# class A:
#     def m1(self):
#         print("m1") #This is m1 method of class A
#
# class B(A):  #B is child class of A, so both m1() & m2() method belong to B class
#     def m2(self):
#         print("m2") #This is m2 method of class B
# bobj=B()
# bobj.m1()  #m1 method from class A
# bobj.m2()  #m2 method from class B

#Example 2: Single Inheritance

# class A:
#     x,y=10,20
#     def m1(self):
#         print(self.x+self.y)
# class B(A):
#     a,b=200,100
#     def m2(self):
#         print(self.a-self.b)

# bobj=B()
# bobj.m1()
# bobj.m2()

#example 3: Myltilevel Inheritance
# class A:
#     x,y=10,20
#     def m1(self):
#         print(self.x+self.y)
# class B(A):
#     a,b=200,100
#     def m2(self):
#         print(self.a-self.b)
# class C(B):
#     i,j=2,3
#     def m3(self):
#         print(self.i*self.j)
# cobj=C()
# cobj.m1()
# cobj.m2()
# cobj.m3()

#example 4: Heirarchy Inheritance
# class A:
#     x,y=10,20
#     def m1(self):
#         print(self.x+self.y)
# class B(A):
#     a,b=200,100
#     def m2(self):
#         print(self.a-self.b)
# class C(A):
#     i,j=2,3
#     def m3(self):
#         print(self.i*self.j)
# bobj=B()
# bobj.m1()
# bobj.m2()
#
# cobj=C()
# cobj.m1()
# cobj.m3()

#example 5: Multiple Inheritance

# class A:
#     x,y=10,20
#     def m1(self):
#         print(self.x+self.y)
# class B:
#     a,b=200,100
#     def m2(self):
#         print(self.a-self.b)
# class C(A,B):
#     i,j=2,3
#     def m3(self):
#         print(self.i*self.j)
# cobj=C()
# cobj.m1()
# cobj.m2()
# cobj.m3()

#example 6: Overriding & calling parent class method using super keyword
# class A:
#     def m1(self):
#         print('this is m1 from class A')
# class B(A):
#     def m1(self):
#         print('this is m1 from class B')  #Overriding method m1 in class B
#         super().m1()  #print parent/super class method using super keyword.
#
# bobj=B()
# bobj.m1() #latest implementation will print

#example 7:
# class A:
#     a,b=10,20
# class B(A):
#     i,j=100,200
#     def m(self,x,y):
#       print(x,y) #access local variables
#       print(self.i+self.j) #class variable using self keyword
#       print(self.a+self.b)
#
# bobj=B()
# bobj.m(1000,2000)

#example 8: overriding variables
# class Parent:
#     name='scott'
# class Child(Parent):
#     name='joe'  #overriding the variable value
#     def test(self):
#         print(super().name)
# cobj=Child()
# print(cobj.name) #access variable directly using keyword name
# cobj.test()

#example 9: overriding methods /Hierarchy inheritance.
# class HDFCBank:
#     def rateofInterest(self):
#         return 0 #interest 0
#
# class MAHBank(HDFCBank):
#     def rateofInterest(self):
#         return 1 #interest 1
# class ICICIBBank(HDFCBank):
#     def rateofInterest(self):
#         return 2 #interest 2
#
# objmah=MAHBank()
# print(objmah.rateofInterest())  #1
#
# objhdfc=HDFCBank()
# print(objhdfc.rateofInterest()) #0

#example 10: overloading  (polymorphism)-  calling method many times

# class Human:
#     def sayhello(self,name=None): #none is default value given
#         if name is not None:
#             print("Hello "+name)
#         else:
#             print("Hello")
# h=Human() #object
# h.sayhello('Agastya') #method call first time.
# h.sayhello()  #method call many times

#example 11: overloading  (polymorphism)-  calling method many times
class Calculation:
    def sum(self, a=0, b=0, c=0):
        print (a + b + c)


calobj = Calculation()
calobj.sum()  #method call first time
calobj.sum(10,20) #method call second time
calobj.sum(100,200,300) #method call third time








