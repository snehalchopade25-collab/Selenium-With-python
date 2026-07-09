#approach 1:

# import sys
#
# sys.path.append('C:/Users/Shree/PyCharmMiscProject/Day 9/package1')
# sys.path.append('C:/Users/Shree/PyCharmMiscProject/Day 9/package1/package2')
#
# import module2
# # import module1
# #
# # module1.display()
# module2.show()

#approach 2:
import sys
sys.path.append('C:/Users/Shree/PyCharmMiscProject/Day 9/package1')
sys.path.append('C:/Users/Shree/PyCharmMiscProject/Day 9/package1/package2')

# from module1 import *
from module2 import *

# display()
show()