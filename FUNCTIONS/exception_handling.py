# try:
#     a = 10
#     b = 0
#     result = a/b
#     print(result)
# except:
#     print("something went wrong!")
# print("completed")


# print("It is a division program")
# print("hello")
# try:
#     num = int(input("enter a number : "))
#     result  = 100/num
#     print("result",result)
# except ValueError:#run when exception occurs
#     print("value is invalid")
# except ZeroDivisionError:
#     print("cannot be divided by zero")
# else:
#     print("program executed successfully.")#if try run successfuly than else will run.
# finally:
#     print("This is a mendatory block")

# age = 15
# try:
#     if age < 18:
#         raise ValueError("Age should 18 or more")
#     print("eliigible")
# except ValueError as e:
#     # print("enter valid value")
#     print("Error. ",e)
# else:
#     print("Access granted")

#class myexception(exception):
#pass

# class invalid_age():
#     pass
# age = 15
# try:
#     if age < 18:
#         raise ValueError("Age should 18 or more")
#     print("eliigible")
# except ValueError as e:
#     # print("enter valid value")
#     print("Error. ",e)
# else:
#     print("Access granted")
# finally:
#     print("run anyway")

# try:
#     print("hello")
# except:
#     print("value invalid")   


# import time

# def task1():
#     print("task1")
#     time.sleep(2)
#     print("tas1 completed")
# def task2():
#     print("task2")
#     time.sleep(3)
#     print("task2 completed")

# task1()
# task2()

#creating a thread.

# import threading
# import time

# def greet1():
#     print("hello")
#     time.sleep(2)
#     print("greet 1 complete")
# def greet2():
#     print("hello sakshi")
#     time.sleep(5)
#     print("greet 2 complete")
# t1 = threading.Thread(target=greet1)
# t2 = threading.Thread(target=greet2)
# t1.start()
# t1.join()
# t2.start()

# print("main program ended")

# import time

# print("Start")
# time.sleep(2)
# print("After waiting")

# import threading

# def greet(name):
#     print("hello",name)
# t1 = threading.Thread(target=greet,args=("sakshi",))
# # t1 = threading.Thread(args=("sakshi",),target=greet)
# t1.start()
# t1.join()


# import threading

# def greet(name,age):
#     print("hello",name,"age",age)
# t1 = threading.Thread(target=greet,args=("sakshi", 21))

import threading

counter = 0
lock = threading.Lock()

def increase_counter():
    global counter
    for _ in range(10000):
        with lock:
            counter += 1
t1 = threading.Thread(target=increase_counter)
t2 = threading.Thread(target=increase_counter)

t1.start()
t2.start()
t1.join()
t2.join()
print("counter: ",counter)

        





   



    

