#Task 1
class Student:
    def __init__(self, fullname, course, age, fees_paid):
        self.fullname = fullname
        self.course = course
        self.age = age
        self.fees_paid = fees_paid

    def display_info(self):
        print(self.fullname)
        print(self.course)
        print(self.age)
        print(self.fees_paid)


student1 = Student("Jane", "Computer Science", 20, 1500)
student1.display_info()
print()
print()


#Task 2
class student:
    def __init__(self, name,reg_no,course):
        self.name = name
        self.reg_no = reg_no
        self.course = course

    def display_info(self):
        print(self.name)
        print(self.reg_no)
        print(self.course)

student1 = student("john", "Cs 101", "Computer Science")
student1.display_info()
print()
student2 = student("Jane", "Cs 102", "Nursing")
student2.display_info()
print()
student3 = student("James", "Cs 103", "Engineering")
student3.display_info()
print()