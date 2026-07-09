#create string variable
#example 1:

#ways to create string variable which storing string value.

# s='welcome'
# s="welcome"
# s=str('welcome')
# s=str("welcome")

#creating empty string variable

# name=""
# name=''
# name=str()

#example 2: ways to create string variables

#mutable--cant change the value of the variable,immutable-can change the value of the variable.
#string are immutable

# str1='welcome'
# print(id(str1)) #id() function. string value stored in memory, id of variable str1 = 2665065042912
#
# str1=str1+'to python'
# print(id(str1)) #id of variable override str1 = 2735430969200, id value is changing hence it is immutable

#example 3: + and with string
# str=('welcome')
# print(str+ ' to python')  #concarenation/loing string
# print(str*3) #print string 3 times

#example 4
# slicing: slicing[] operator
#starting index=0
# ending index=1


# str=('welcome')
# print(str[1:3]) #from 0 to 3
#
# str=('python')
# print(str[:6]) #from 0 to 6
#
# str=('welcome')
# print(str[2:]) #from 2 to complete given string
#
# print(str[1:-1]) #from 1 and remove last character

#example 5: ord()- ASCII char of no and char()
# print(ord('A')) #65 ASCII no of char A
#
# print(chr(65)) #print char A for given ASCII value 65

#example 6: max() min() len() function

# print(max('abc')) #c
# print(min('abc')) #a
# print(len('abc')) #3

#example 7 in, not in operators
#in operator

# s='welcome'
# print('come' in s) #True- in operator returns True or false booleans values checks particular string is present original string or not.
#
#
# s='welcome'
# print('python' in s) #false- python string not present in original string welcome

# #not in operator exact opposite of in operator

# s='welcome'
# print('come' not in s) #False
#
# s='welcome'
# print('python' not in s) #True

#example 8: string comparison
# print('abc' == 'abc') #True
# print('abc' >= 'abcd') #False
# print('abc' <= 'abcd') #True
# print('abc' > 'abcd') #False
# print('abc' < 'abcd') #True
# print('abc' != 'abcd') #True
# print('abc' >= '') #True

#example 9: testing strings True/False

# s='welcome to python'
# print(s.isalnum()) #False - contain no number
# print('welcome'.isalpha()) #True- contain alphabets
# print('2012'.isdigit()) #True - yes, 2012 is digit
# print('first Number'.isidentifier()) #False- identifier is reserved keyword, first Number is not keyword hence false
# print(s.islower()) #True- string is lowercase
# print("WELCOME".isupper()) #True- yes, WELCOME is uppercase
# print(' '.isspace()) #True-contain space in given string ' '

#example 10- searching for substring
# s='welcome to python'
#
# print(s.endswith('thon')) #True string ending with python
# print(s.startswith('good')) #false string is not starting with good
# print(s.find('come')) #3 comp starts at 3rd position
# print(s.find('good')) #-1 string not present in given string
# print(s.count('t')) #2 t 2 times present in string.

#example 11: converting string
# s='string PYTHON'
# S1=s.capitalize()# first letter is capitalize
# print(S1)
#
# s2=s.title()#each letter in eah word is capitalize
# print(s2)
#
# s3=s.lower()#all char in lowercase
# print(s3)
#
# s4=s.upper()#all char in uppercase
# print(s4)
#
# s5=s.swapcase()#change lower to upper and upper to lower in string char
# print(s5)
# s6=s.replace('on','in')#replace letters
# print(s6)

#example 12 : reverse string
#method 1:
# s='welcome'
# rev_str=''
# for i in s: #emoclew
#     rev_str=i+rev_str #e+m+o+c+l+e+W
# print('Reversed string is:', rev_str)

#method 2:
s='welcome'
rev_str=s[::-1] #s[start:end:-1]
print('Reversed string is:', rev_str) #emoclew
