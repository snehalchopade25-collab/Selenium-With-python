#Concatenation

# print(10+20) #20 valid
# print(10.5+20.0) #30.5 valid
# print(10+10.5) #20.5 valid

print('welcome'+'python') #welcomepython valid -joins two string

# print(True+5) #True=1 False=0 (1+5)=6 valid
# print(False+5) #True=1 False=0 (0+5)=5 valid
# print(True+True)  #True=1 False=0 (1+1)=2 valid
# print(False+False)  #True=1 False=0 (0+0)=0 valid

print(10+'welcome') #int+string not valid statement, it will give error
print(10.5+'welcome') #float+string not valid statement
print(True+'welcome') #Boolean 1+string not valid statement
print(False+'welcome') #Boolean 0+string not valid statement

#TypeError: unsupported operand type(s) for +: 'int' and 'str'
