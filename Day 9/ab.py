#class module 3

#approach 1
# import a
# import b
# obj1=a.Animal() #create object
# obj1.display()
# obj2=b.Bird()
# obj2.display()  #display method

#approach 2:
from a import Animal
from b import Bird

obj1 = Animal()
obj2 = Bird()

obj1.display()
obj2.display()