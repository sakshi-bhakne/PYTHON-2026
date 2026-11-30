import datetime

class Employee:
    def __init__(self,Emp_name,Emp_id,Salary,Join_date):
        self.Emp_name = Emp_name
        self.Emp_id =  Emp_id
        self.Salary = Salary
        self.Join_date = Join_date
    def get_salary(self):
        return self.Salary
    def set_salary(self,new_salary):
        try:
            if new_salary > 30000 :
                self.Salary = new_salary
                print("salary increased!")
            else:
                print("No updations.")
        except TypeError:
            print("Error: salary must be a number")
    

       
    def display(self):
        print("Name: ",self.Emp_name)
        print("Emp_id",self.Emp_id)
        print("Salary:",self.Salary)
        print("Joining_date:",self.Join_date)
try:
    e1 = Employee("Sakshi",101,30000,datetime.date(2023,6,7))
    # e1.display()
    e2 = Employee("Madhuri",102,40000,datetime.date(2024,8,9))
    # e2.display()

    print("old salary: ",e1.get_salary())
    e1.set_salary(65000)
    e1.display()
    print("updated salary: ",e1.get_salary())
    e2.set_salary(50000)
    print("updated salary: ",e2.get_salary())
    e2.display()
except Exception as e :
    print("erroe: ",e)
finally:
    print("Program completed.")





