class office:
    def __init__(self,e_name,e_id,salary):
        self.e_name = e_name
        self.e_id = e_id
        self.salary = salary
    def display(self):
        print("e_name: ",self.e_name)
        print("e_id: ",self.e_id)
        print("salary: ",self.salary)
    def increase_salary(self,new_salary):
        if new_salary > 0:
            self.salary = self.salary +  new_salary
            print("salary updated successfully!")
            print("updated salary: ",self.salary)
        else:
            print("invalid salary")
e1 = office("sakshi",101,50000)
e1.display()
e1.increase_salary(7000)

        