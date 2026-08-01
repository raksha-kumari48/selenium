# We are creating a class
class A:
    # This is class function
    def welcome(self):
        print("This is class function")


# To call any member of class, create object of that class
obj=A()
# call functions of class by using object
obj.welcome()



class A:

    #Function with no argument and no return value
    def hello(self):
        print("hello world")

    # Function, which will take 2 argument, sum value and display
    def sum(self,a,b):
        c=a+b
        print("sum is - " + str(c))

    # Function which will take argument and return value as well
    def mul(self,a,b):
        c=a*b
        return c

obj=A()
x=obj.mul(10,20)
print(x)

# Constructor
class A:
    def init(self):
        print("This is class constructor")

    def add(self,a,b):
        print(a+b)
    def sub(self,a,b):
        return a-b

o =A()
o.add(23,11)
x=o.sub(11,3)
print(x)