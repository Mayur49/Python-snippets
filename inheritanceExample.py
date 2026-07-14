class Employee:
    start_time="9AM"
    end_time= "4PM"

    def change_time(self, new_end_time):
        self.end_time=new_end_time


class Teacher(Employee):
    def __init__(self,subject):
        self.subject=subject

class Adminstaff(Employee):
    def __init__(self,role):
        self.role=role
        
t1 = Teacher("Math")
t1.change_time("5pm")
t2= Adminstaff("cashier")
print(t1.subject, t1.start_time, t1.end_time)


print(t2.role, t2.start_time, t2.end_time)