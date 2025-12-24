class Student:
    class_year = 2024
    numberofstudents = 0
    def __init__(self, name, age):
        self.name = name
        self.age = age 
        Student.numberofstudents+=1

student1  = Student("Benjamin", 24)
student2  = Student("Shumba", 25)
student3  = Student("Tony", 28)
student4  = Student("Huseyn", 24)
print(student2.name)
print(student2.age)
print(student2.class_year)
print(Student.class_year)

print(Student.numberofstudents)