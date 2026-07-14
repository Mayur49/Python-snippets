class Teacher:
    def running(self):
        print("teacher is running")

class Student(Teacher):
    def running(self):
        super().__init__
        print("student is running")

t1= Student()
t1.running()