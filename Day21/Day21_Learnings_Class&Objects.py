class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

student1= Student("John",34)
student2 = Student("Rock",25)

print(student1.name,student1.age)
print(student2.name,student2.age)

class Employee:
    def __init__ (self, name, salary):
        self.name = name
        self.salary = salary

    def display_salary(self):
        print("salary:", self.salary)


employee1 = Employee("Arun", 30000)
employee2 = Employee("Priya", 45000)

print(employee1.name, employee1.salary)
print(employee2.name,employee2.salary)

employee1.display_salary()
employee2.display_salary()

class Goa:
    name="ie"
    drink=""

    def party(self):
        print("lets party")

    def beach(self):
        print("Enjoying at beach")

ramesh = Goa()
suresh = Goa()
suresh.name= "SURESH"
ramesh.name = "RAMESH"
ramesh.drink="Yes"
suresh.drink="No"
print(suresh.name)
print("Does suresh drink:",suresh.drink)
print(ramesh.name)
print("Does ramesh drink:",ramesh.drink)
# print(suresh.beach) 
# print(Goa.party)
suresh.beach()
ramesh.party()

class laptop:
    price = 0
    processor = " "
    ram = " "

hp =laptop()
dell = laptop()

hp.price=50000
hp.processor="i5"
hp.ram="8GB"

dell.price = 60000
dell.processor = "i9"
dell.ram = "16GB"

print("HP:",hp.price)
print("HP RAM:",hp.ram)
print("Dell Processor:",dell.processor)

class Laptop:
    price = 0
    def __init__(self):
        # self.price=0
        self.ram = ""
        self.processor = ""
    def display(self):
        print("ram:", self.ram)
        print("Processor:",self.processor)

hp =Laptop()
# hp.price = 59999
hp.ram = "8GB"
hp.processor = "i9"

print(hp.price)
print(hp.ram)
hp.__init__()

class student:
    def __init__(self):
        self.name="Keirthika"
        self.regno = "RA2211026050047"

    def display(self):
        print("Name:",self.name)
        print("RegNo.:",self.regno)

s1=student()
s2=student()

s1.name="Manoj"
s1.regno="1"

s2.name="Lucky"
s2.regno="2"

# print(s1.name)
# print(s1.regno)
s1.display()
s2.display()

class Fruit():
    def __init__(self,col):
        self.color = col
apple = Fruit("red")

# apple.color="red"
print(apple.color)

class teacher:
    def __init__(self,name,reg):
        self.name=name
        self.regno= reg
    def display(self):
        print("Name:",self.name)
        print("RegisterNo:",self.regno)

t1 = teacher("Athi","01")
t2 = teacher("Bathi","02")

# print(t1.name)
# print(t1.regno)

# print(t2.name)
# print(t2.regno)
t1.display()
t2.display()

class Calculator:
    def __init__(self,a,b):
        self.num1=a
        self.num2=b
    def add(self):
        print("add:",self.num1 + self.num2)
        print("sub:",self.num1 - self.num2)
        print("mul:",self.num1 * self.num2)
        print("div:",self.num1//self.num2)

obj1 = Calculator(10,2)
obj1.add()

obj2 = Calculator(2,3)
obj2.add()

class calc:
    def add(self,a,b):
        print("add:", a+b)
obj1 = calc()
obj1.add(23,34)

class phone():
    def __init__ (self,brand,price,chargertype):
        self.brand=brand
        self.price=price
        self.chargertype=chargertype

    def display(self):
        print("Brand:",self.brand)
        print("Price:",self.price)
        print("Type:",self.chargertype)

samsung = phone("samsung",10000,"C-type")
samsung.display()

