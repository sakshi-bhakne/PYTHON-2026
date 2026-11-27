#simple function:
def my_function():
    print("Hello Sakshi!")
my_function()

#function with return value:
def my_function():
    return "Hello from Sakshi"
message = my_function()
print(message)

#function with arguements
def greet(name):
    print("Hello",name)
greet("Sampada")
#     return "Hello" + name
# print(greet("Sakshi"))

#default parameter:
def my_function(name = "friend"):
    return "Hello" +  name
print(my_function("sakshi"))
print(my_function())
#     print("Hello",name)
# my_function("Sakshi")
# my_function()

#keyword argument:
def my_function(animal,name):
    print("i have a", animal)
    print("My",animal,"'s name is ",name)
my_function(name ="sushi",animal="cat")

#position only parameter
def my_function(name,/):
    print("hello",name)
my_function("sakshi")
# my_function(name="sampada")

#keyword only parameter:
def my_function(*,name):
    print("Hello",name)
my_function(name="sampada")

#find maximum value:
def get_max(*num):
    if len(num) == 0:
        return None
    max_num = num[0]
    for n in num:
        if n > max_num:
            max_num = n 
    return max_num
print(get_max(90,85,67,78,65))
print(get_max('sakshi','sampada','sujal','sai','tejas'))

#LEGB RULE:

x = "global"

def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print("Inner: ",x)
    inner()
    print("outer: ",x)
outer()
print("Global: ",x)

#using Global:
x = "global"

def change_global():
    global x
    x = "modified by global"
change_global()
print(x)

#using non local:
def outer():
    x = "enclosing"
    #y = 3
    def inner():
        nonlocal x
        x = "modified by nonlocal"
    inner()
    print("outer: ",x)
outer()

#without global or nonlocal
x = "global"

def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print("inner: ",x)
    inner()
    print("outer: ",x)
outer()
print("global: ",x)
    