# def generate_full_name ():
#     first_name = 'Asabeneh'
#     last_name = 'Yetayeh'
#     space = ' '
#     full_name = first_name + space + last_name
#     print(full_name)
# generate_full_name () # calling a function

def add_two_numbers ():
    first_num = 12
    sec_num = 23
    total = first_num + sec_num
    print(total)
add_two_numbers()

#function returning a value
def add(a,b):
    a =6
    b =7
    c = a+b
    print (c)
add(2,2)

def greetings (name):
    message = name + ', welcome to Python for Everyone!'
    return message
print(greetings('Asabeneh'))

def add_ten(num):
    ten = 10
    return num + ten
print(add_ten(90))

# def square_number(x):
#     return x * x
# print(square_number(3))

# def area_of_circle(r):
#     pi = 3.14
#     return pi * r ** r
# print(area_of_circle(5))

# def sum_of_numbers(n):
#     total = 0
#     for i in range(n+1):
#         total += i
#     return total
# print(sum_of_numbers(10))
# print(sum_of_numbers(100))

def generate_full_name(first_name,last_name):
    space = ' '
    full_name = first_name + space+ last_name
    return full_name
print(generate_full_name('Full_name :' , generate_full_name('keirthika' , 'thulasidoss')))

def sum_of_two_numbers(num_one,num_two):
    sum = num_one + num_two
    return sum
print(sum_of_two_numbers(12,23))

def area_of_circle(pi,r):
    area = pi * r**r * 2
    return area
print(area_of_circle(3.14,2))

def calculate_age(present_yr,birth_yr):
    age = present_yr - birth_yr
    return age
print('Age : ',calculate_age(2026,2004))

# def weight_of_object(mass,gravity):
#     weight = mass * gravity
#     return weight
# print('Weight is:', weight_of_object(100,9.81), 'N')

def weight_of_object(mass,gravity):
    weight = str(mass * gravity) + ' N'
    return weight
print('Weight is:', weight_of_object(100,9.81))

# Passing Arguments with Key and Value
def full_name(first_name,last_name):
    generate_full_name = first_name + last_name
    return generate_full_name
print('The name is:',generate_full_name(last_name='thulasidoss',first_name='keirthika'))

# Function Returning a Value - Part 2
def print_name(firstname):
    return firstname
print(print_name('keirthika')) 

#returning boolean function
def is_even(n):
    if n % 2 == 0:
       return True
    return False
print('the number is:',is_even(23986))
print(is_even(23423))

#returning a list
def find_even(n):
    even=[]
    for i in range (n+1):
        if i%2==0:
            even.append(i)
    return even
print(find_even(10))

#Function with Default Parameters
def greet(name = 'peter'):
    msg = name + ' Welcome to new environment'
    return msg
print(greet())
print(greet('paul'))

#Arbitary number of aeguements
def sum_of_numbers(*nums):
    total = 0
    for num in nums:
        total += num #total = total + num
    return total
print(sum_of_numbers(2,3,4,5,6,6,42,341))

#Default and Arbitrary Number of Parameters in Functions
def generate_groups(team, *param):
    print(team)
    for i in param:
        print(i)
generate_groups('David','Anil','Kiran')

#Function as a Parameter of Another Function
#You can pass functions around as parameters
def square_number (n):
    return n ** n
def do_something(f, x):
    return f(x)
print(do_something(square_number, 3)) # 27
