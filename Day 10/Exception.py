#example 1:
# print('this is starting point of program')
# print('this is starting point of program')
# print('this is starting point of program')
# try:
#        print(x)  #NameError: name 'x' is not defined
# except:
#        print('exception occured')
# print('this is end of program') #because of exception below 3 line code did not execute to handle this need to write exception handling statement as given in row 5,6,7,8.
# print('this is end of program')
# print('this is end of program')

#example 2:
# print('this is starting point of program')
# print('program in progress')
# try:
#       print(10/0)
# except ZeroDivisionError:
#     print('exception: ZeroDivisionError occured and cleared')
#
# print('program completed')

#example 3: multiple exception block--try except else finally
# try:
#     num1, num2 = 10,0
#     result = num1 / num2
#     print('result is:', result)
# except ZeroDivisionError:
#     print('exception: ZeroDivisionError occured and cleared')
# except SyntaxError:
#     print('exception: SyntaxError occured and cleared')
# except:
#     print('exception: Other exception occured')
# else:
#     print('exception: Exception not raised') #if no exception not occured else block executed
# finally:
#     print('program completed') #if exception occured/not occured finally block will execute.

#example 4: raising our own exception--user defined exception--passing wrong value.

def number(num):
    if num<0:
        raise ValueError('Only integers are allowed')
    if num%2==0:
        print('Even')
    else:
        print('Odd')
print('checking number is odd or even')
num=-1
try:
    number(num)
except ValueError:
    print('ValueError exception occured')

print('Done')


