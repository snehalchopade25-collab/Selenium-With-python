#python file itself called as module
#2.	How to call function from one module to another

#approach 1
# import Calculator
# Calculator.add(100,200)
# Calculator.mul(10,20)

# #approach 2
# from Calculator import add,mul  #from calculator module
# add(100,200)
# mul(10,20)

#approach 3:  #call all function using *

from Calculator import *
add(100,200)
mul(10,20)


