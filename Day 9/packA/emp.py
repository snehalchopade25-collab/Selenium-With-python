class Employee:
    def __init__(self, eid, ename, salary):
        self.eid = eid #class variable created by using self key
        self.ename = ename
        self.salary = salary
    def display(self):
        print(self.eid,self.ename,self.salary)
