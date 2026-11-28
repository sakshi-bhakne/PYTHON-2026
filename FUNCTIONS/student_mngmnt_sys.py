#Que:Create a Student class with a constructor that accepts roll number, name and marks. Create an object and display student details.
class Student:
    #This is constructor.
    def __init__(self,roll_no,name,marks):
       self.name = name
       self.roll_no = roll_no
       self.marks = marks
    #This is a method to display the information 
    def display(self):#self is the reference to the current obj,used to access the variables and methods of that obj.
        print("Name: ",self.name)
        print("Roll_no: ",self.roll_no)
        print("Marks: ",self.marks)
#Create an obj.
s1 = Student("Sakshi",101,80)
#Call display method.
s1.display()

#Steps:
# 1.create class - class classname:
# 2.create constructor - def __init__(self,name,marks)
# 3.store values - self.marks = marks
# 4.create display method - def display(self)
# 5.create an object - s1 = Student(101,"sakshi",90)
# 6.call method - s1.display
# 7display output - output

