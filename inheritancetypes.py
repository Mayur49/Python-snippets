'''
class Employee:
    start_time="9AM"
    end_time= "4PM"

    def change_time(self, new_end_time):
        self.end_time=new_end_time


class Adminstaff(Employee):
    def __init__(self,role):
        self.role=role

class accountant(Adminstaff):
    def __init__(self, salary,role):
        super().__init__(role)
        self.salary=salary
    
acc1= accountant(24000, "CA")

print(acc1.role, acc1.salary, acc1.start_time, acc1.end_time)
'''


'''multiple Inheritance'''

class Teacher:
    def __init__(self, salary):
        self.salary=salary

class Student:
    def __init__(self, cgpa):
        self.cgpa=cgpa

class TA(Teacher, Student):
    def __init__(self, salary,cgpa, name):
        super().__init__( salary)
        Student.__init__(self,cgpa)
        self.name = name

t1= TA(12000, 8.9, "mayur")

print(t1.salary, t1.cgpa, t1.name)