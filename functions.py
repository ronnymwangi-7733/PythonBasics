#Functions/Methods - A block of cord used to perform a task

# 1. Standard library functions/Inbuilt functions - Already exists

y = max(56, 67, 345, 213, 5667, 6778, 2344)
print(y)
x = min(56, 67, 345, 213, 5667, 6778, 2344)
print(x)

# 2. User-Defined functions
def school ():
    print("eMobilis")
school() #Calling a function

#Parameters/Variables
def multiply(x, y):
    print(x * y)
multiply(34, 10)
multiply(15, 5)
multiply(20, 5)

#Python program to display details of five employees at eMobilis
#Use a User defined function with the help of parameters and arguments
#Details - Fullname, Position, age, gender

def employee(Fullname, position, age, gender ):
    print(Fullname,  position,  age,  gender)
employee("Glory Akinyi", "Lecturer", 27, "Female")
employee("Daniel Wilberforce", "Dean", 56, "Male")
employee("Lentine Khakhai", "Admin", 25, "Female")
employee("Samuel Guzman", "Secretary", 34, "Male")
employee("Samson Kinyua", "Technician", 21, "Male")


