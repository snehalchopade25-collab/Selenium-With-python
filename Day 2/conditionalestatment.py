#conditional statement
#if if..else elif
from operator import truediv

#example 1: print a person is eligible for vote or not
#age>=18

age=20
if age>=18:
    print('Eligible for vote')
else:
    print('Not eligible for vote')
# elif age>=18:
#     print('eligible for vote')
# else:
#     print('Not eligible for vote')

#example 2:
# if False:
#     print('True')
# else:
#     print('False')

#example 3 except only boolean value 0/1 no other numbers allowed in if else statement only True /False .
# if 1:
#     print('one')
# else:
#     print('not one')

#example 4: find a number is even/odd num%2=0
# num=11
# if num%2==0:
#     print('even')
# else:
#     print('odd')

#example 5: if else in single line (ternary operator)
# num=10
# print('even') if num%2==0 else print('odd')

#example 6: if else multiple statement in single line (ternary operator)
# a=5
# {print('hello'),print('python')} if a>=10 else {print('Hi'),print('Java')}

#example 7: multiple condition using elif
weekno= 8
if weekno==1:
    print('Sunday')
elif weekno==2:
    print('Monday')
elif weekno==3:
    print('Tuesday')
elif weekno==4:
    print('Wednesday')
elif weekno==5:
    print('Thursday')
elif weekno==6:
    print('Friday')
elif weekno==7:
    print('Saturday')
else:
    print('Invalid weekno')
