#it is a class that stores or manages multiple objects
class student:
    def __init__(self,name):
        self.name = name
    def display(self):
        print("Student: ",self.name)
class college:
    def __init__(self):
        self.students = []
    def add_students(self,student):
        self.students.append(student)
    def display_students(self):
        for s in self.students:
            s.display()
s1 = student("sakshi")
s2 = student("sampada")

c1 = college()

c1.add_students(s1)
c1.add_students(s2)

c1.display_students()

