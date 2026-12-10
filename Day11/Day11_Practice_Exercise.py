# Declare a function add_two_numbers. It takes two parameters and it returns a sum.
# def add_two_numbers(x,y):
#     total = 56 + 65
#     return total
# print(add_two_numbers(23,45))

def add_two_numbers(num1, num2):
    total = num1 + num2
    return total
print(add_two_numbers(22,44))

#Area of a circle is calculated as follows: area = π x r x r.
#  Write a function that calculates area_of_circle.
def area_of_circle(r):
    pi = 3.14
    area = pi * r * r
    return area
print(area_of_circle(4))

# Write a function called add_all_nums which takes arbitrary number of arguments and
# sums all the arguments. Check if all the list items are number types. 
# If not do give a reasonable feedback.

def add_all_nums(*nums):
    total = 0
    for num in nums:
        if isinstance(num, (int,float)):
            total += num
        else:
            print("only number is allowed")
    return total
print(add_all_nums(23,324,43,13))
print(add_all_nums(23,34,'keir'))

#Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32.
#  Write a function which converts °C to °F, convert_celsius_to-fahrenheit.
def convert_C_to_F(Celsius):
    fahrenheit = Celsius * 9/5 + 32
    return fahrenheit
print(convert_C_to_F(537))

#Write a function called check-season, 
# it takes a month parameter and returns the season: Autumn, Winter, Spring or Summer.
def check_season(month):
    if month in ['March', 'April', 'May']:
        return ('It is spring')
    elif month in  ['June','July','August']:
            return ('It is summer')
    elif month in ['September','October','November']:
                return ('It is Autumn')
    elif month in ['December','January','February']:
                    return('It is Winter')
    else:
          print('Invalid month')
   
print(check_season('October'))               
print(check_season('November'))
print(check_season('May'))

#Write a function called calculate_slope which return the slope of a linear equation
def calculate_slope(x1,x2,y1,y2):
      slope = y2 - y1 / x2 - x1
      return slope
print(calculate_slope(5,8,4,6))

#Quadratic equation is calculated as follows: ax² + bx + c = 0. Write a function
#  which calculates solution set of a quadratic equation, solve_quadratic_eqn.
import math 
def solve_quadratic_eqn(a,b,c,):
      discriminant = b**2 - 4*a*c
      if discriminant>0:
       x1 = (-b + math.sqrt(discriminant)) / (a*2)
       x2 = (-b - math.sqrt(discriminant)) / (a*2)
       return x1, x2
      else: 
            return 'no real solution'

print(solve_quadratic_eqn(1,-5,6))

#Declare a function named print_list.
#  It takes a list as a parameter and it prints out each element of the list.
def print_list(element):
      
      for ele in element:
            print (ele)
           
fruits = ['apple','grapes','melon']
print(print_list(fruits))

#Declare a function named reverse_list. 
# It takes an array as a parameter and it returns the reverse of the array (use loops).
# print(reverse_list([1, 2, 3, 4, 5]))
# [5, 4, 3, 2, 1]
# print(reverse_list(["A", "B", "C"])) 
# ["C", "B", "A"]
            
def reversed_list(items):
      reversed_item=[]
      for item in items:
            reversed_item.insert(0,item)
      return reversed_list
print(reversed_list([1,2,3,4,5]))
print(reversed_list(['a','b','c']))

#Declare a function named capitalize_list_items. 
# It takes a list as a parameter and it returns a capitalized list of items
def capitalize_list_items(items):
      capitalised_item = []
      for item in items:
            capitalised_item.append(item.upper())
      return capitalised_item
print(capitalize_list_items(['keirthi','charan','ram','bhuvana']))

#Declare a function named add_item. It takes a list and an item parameters. 
# It returns a list with the item added at the end.
# food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk'];
# print(add_item(food_stuff, 'Meat'))     # ['Potato', 'Tomato', 'Mango', 'Milk','Meat'];
# numbers = [2, 3, 7, 9];
# print(add_item(numbers, 5))      # [2, 3, 7, 9, 5]

def add_item(list,item):
      list.append(item)
      return list


food_stuff = ['Potato','Tomato','Mango','Milk']      
print(add_item(food_stuff,'Meat'))

numbers = [2,3,7,9]
print(add_item(numbers,5))

#Declare a function named remove_item. It takes a list and an item parameters.
#  It returns a list with the item removed from it.
# food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
# print(remove_item(food_stuff, 'Mango'))  # ['Potato', 'Tomato', 'Milk'];
# numbers = [2, 3, 7, 9]
# print(remove_item(numbers, 3))  # [2, 7, 9]
def remove_item(list,item):
      list.remove(item)
      return list
food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(remove_item(food_stuff,'Mango'))

numbers = [2, 3, 7, 9]
print(remove_item(numbers, 3))

#Declare a function named sum_of_numbers. It takes a number parameter and it adds all the numbers in that range.
# print(sum_of_numbers(5))  # 15
# print(sum_of_numbers(10)) # 55
# print(sum_of_numbers(100)) # 5050

def sum_of_numbers(nums):
      total = 0
      for num in range(1,nums+1):
            total += num
      return total 

print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(100))

#Declare a function named sum_of_odds. 
# It takes a number parameter and it adds all the odd numbers in that range.
def sum_of_odds(number):
      total = 0
      for num in range(number):
            if num%2 != 0:
                  total += num
      return total
print(sum_of_odds(90))

#Declare a function named sum_of_even. 
# It takes a number parameter and it adds all the even numbers in that - range.

def sum_of_even(number):
      total = 0
      for num in range(number+1):
            if num%2 == 0:
                  total += num
      return total
print(sum_of_even(90))      

#Declare a function named evens_and_odds . It takes a positive 
# integer as parameter and it counts number of evens and odds in the number.
    # print(evens_and_odds(100))
    # The number of odds are 50.
    # The number of evens are 51.
def even_and_odds(posi_num):
      even_num = 0
      odd_num = 0
      for num in range(0, posi_num + 1 ):
            if num%2 == 0:
             even_num += 1
            else:
                  odd_num += 1

      return even_num, odd_num
print(even_and_odds(150))

#1. Call your function factorial, it takes a whole number as a parameter 
# and it return a factorial of the number

def factorial(whole_num):
      numbers = 1
      for i in range(1,whole_num+1):
            numbers *= i
      return numbers 
print(factorial(8))

#Call your function is_empty, it takes a parameter and it checks if it is empty or not
def is_empty(param):
      if param == ():
            return 'empty'
      else:
            return 'not'

print(is_empty( ()))
print(is_empty(5))

#Write different functions which take lists. They should calculate_mean, 
# calculate_median, calculate_mode, calculate_range, calculate_variance, 
# calculate_std (standard deviation).
def cal_mean(numbers):
      total = 0
      for i in numbers:
            total += i
      return total / len(numbers)
print(cal_mean([1,2,3,4,5,5]))

#Write a function called greet which takes a default argument, name. 
# If no argument is supplied it should print "Hello, Guest!", otherwise it should greet the person by name.
    # greet()
    # # "Hello, Guest!
    # greet("Alice")
    # # "Hello, Alice!"
def greet(name='Guest'):
      print('Hello ' + name + '!')
greet ()
greet('Alice')

# Create a function called show_args to take an arbitrary number of named arguments and
#  print their names and values.
# show_args(name="Alice", age=30, city="New York")
# # Received: name: Alice, age: 30, city: New York
# show_args(name="Bob", pet="Fluffy, the bunny")
# Received: name: Bob, pet: Fluffy, the bunny
def show_args(**kwargs):
      for key, value in kwargs.items():
            print(f"{key}:{value}")
show_args(name="Alice", age=30, city="New York")
show_args(name="Bob", pet="Fluffy, the bunny")