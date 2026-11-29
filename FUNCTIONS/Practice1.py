class Employee:
    def __init__(self,Emp_id,Emp_name,Salary):
       self.Emp_id = Emp_id
       self.Emp_name = Emp_name
       self.Salary = Salary
    def display(self):
        print("Employee Id:  ",self.Emp_id)
        print("Employee name: ",self.Emp_name)
        print("Salary: ",self.Salary)
    def get_salary(self,):
        return self.Salary
    def set_salary(self,new_salary):
        if new_salary > 50000:
            self.Salary = new_salary
            print("Salary updated")
        else:
            print("No updations")
    def cal_bonus(self):
        if self.Salary >= 50000:
            return self.Salary * 0.10
        else: 
            return self.Salary*0.05
class Department:
    def __init__(self):
        self.employees = []
    def add_employees(self,employees):
        self.employees.append(employees)
    def display(self):
        for e in self.employees:
            e.display()

e1 = Employee(101,"Sakshi",50000)
e1.display()

print("Old salary: ",e1.get_salary())

e1.set_salary(650000)
print("updated salary: ",e1.get_salary())

print("salary: ",e1.cal_bonus())

#employee obj
e2 = Employee(102,"sampada",45000)
e3 =Employee( 103,"sujal",50000)
#create department obj
d1 = Department()
#adding employees
d1.add_employees(e2)
d1.add_employees(e3)
#display department employees 
print("department employees: ")
d1.display()