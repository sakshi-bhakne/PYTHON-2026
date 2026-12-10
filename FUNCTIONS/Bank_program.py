class BankAccount:
    def __init__(self,Name,Account_no,Balance): #this is constructor
        self.Name = Name
        self.Account_no = Account_no
        self.__Balance = Balance
    def display(self):#this is display method,it is displaying account details.
        print("Name: ",self.Name)
        print("Account_no: ",self.Account_no)
        print("Balance: ",self.__Balance)
    def deposit(self,amount):# Deposit method
        self.__Balance =  self.__Balance + amount
        print("Amount deposited successfully!")
        print("deposited amount: ",amount)
        print("updated account balance: ",self.__Balance)
    def withdraw(self,amount):#withdraw method
        if amount <= self.__Balance:
            self.__Balance = self.__Balance - amount
            print("Withdrawal successful!")
        else:
            print("insufficient balance!")
    def check_balance(self):#Check balance method
        print("Currect account balance: ",self.__Balance)
    def get_balance(self):
        return self.__Balance
    def set_balance(self,new_balance):
        if new_balance>= 0:
            self.__Balance = self.__Balance + new_balance
            print("balance updated successfully!")
        else:
            print("invalid balance")
class saving_account(BankAccount):
    def cal_intrest(self):
        intrest = self.get_balance() * 5/100
        print("intrest: ",intrest)
    


#create chile classs obj.

a1 = BankAccount("Sakshi",101,10000)#a1 is a object.we have created one object.
a1.display()#calling display method to display the information given to the object
a1.deposit(5000)
a1.withdraw(1000)
a1.check_balance()

print("current balance: ",a1.get_balance())#using getter

a1.set_balance(2000)
print("New balance: ",a1.get_balance())#using stter

s1 = saving_account("sakshi",101,57000)
s1.display()
s1.cal_intrest()



