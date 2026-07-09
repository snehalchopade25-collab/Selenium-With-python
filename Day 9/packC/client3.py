#approach 1

# import sys
# sys.path.append('C:/Users/Shree/PyCharmMiscProject/Day 9/packA')
# sys.path.append('C:/Users/Shree/PyCharmMiscProject/Day 9/packB')
#
# import emp
# import stu
# empobj=emp.Employee(1,'john',10000)
# stuobj=stu.Stu(2,'scott', 70)
#
# empobj.display()
# stuobj.display()

#approach 2

# import sys
# sys.path.append('C:/Users/Shree/PyCharmMiscProject/Day 9/packA')
# sys.path.append('C:/Users/Shree/PyCharmMiscProject/Day 9/packB')
#
# from emp import *
# from stu import *

# from emp import Employee
from stu import Stu

# empobj=Employee(1,'john',10000)
stuobj=stu(2,'scott', 70)
# empobj.display()
stuobj.display()