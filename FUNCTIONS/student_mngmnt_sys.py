#Que:Create a Student class with a constructor that accepts roll number, name and marks. Create an object and display student details.
class Student:
    #This is constructor.
    def __init__(self,name,roll_no,marks):
       self.name = name
       self.roll_no = roll_no
       self.marks = marks
    #Getter method:
    def get_marks(self):
        return self.marks
    #setter method:
    def set_marks(self,new_marks):
        if new_marks >= 0 and new_marks<= 100:
            self.marks = new_marks
            print("Marks updated")
        else:
            print("Invalid marks")
    #This is a method to display the information 
    def display(self):#self is the reference to the current obj,used to access the variables and methods of that obj.
        print("Name: ",self.name)
        print("Roll_no: ",self.roll_no)
        print("Marks: ",self.marks)
try:
    roll_no = int(input("enter roll number : "))
    name = input("enter name : ")
    marks = int(input("enter marks: "))

    if marks <  0 or marks> 100:
        raise ValueError("marks must be between 0 and 100.")
    s1 = Student(name,roll_no,marks)
    s1.display()
except ValueError as e :
    print("Erroe: ",e)
finally:
    print("Program completed")


#Create an obj.
s1 = Student("Sakshi",101,80)
#Call display method.
# s1.display()

#get marks:
print("old marks: ",s1.get_marks())
#update marks:
s1.set_marks(95)
s1.display()

#Steps:
# 1.create class - class classname:
# 2.create constructor - def __init__(self,name,marks)
# 3.store values - self.marks = marks
# 4.create display method - def display(self)
# 5.create an object - s1 = Student(101,"sakshi",90)
# 6.call method - s1.display
# 7display output - output

