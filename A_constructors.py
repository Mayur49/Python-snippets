class Students:
    
    def __init__(self):
        print("this is default constructor")
    
    def __init__(self,name,cgpa): #pameterized constructor
        self.name = name
        self.cgpa = cgpa
    

    def get_cgpa(self):
        return self.cgpa

stud1 = Students("Mayur", 9.4)
stud2 = Students("Sonal", 9.8)
stud3 = Students("Anmay", 9.9)

print(stud1.name)
print(stud2.name)
print(stud3.cgpa)


print(stud1.get_cgpa())
print(stud2.get_cgpa())
print(stud3.get_cgpa())