class Employee:
    def __init__(self,Emp_name,Emp_id,Salary):
        self.Emp_name = Emp_name
        self.Emp_id =  Emp_id
        self.Salary = Salary
    def get_salary(self):
        return self.Salary
    def set_salary(self,new_salary):
        if new_salary > 30000 :
            self.Salary = new_salary
            print("salary increased!")
        else:
            print("No updations.")
    def display(self):
        print(self.Emp_name)
        print(self.Emp_id)
        print(self.Salary)
e1 = Employee("Sakshi",101,30000)
# e1.display()
e2 = Employee("Madhuri",102,40000)
e2.display()

print("old salary: ",e1.get_salary())
e1.set_salary(65000)
print("updated salary: ")
e1.display()
