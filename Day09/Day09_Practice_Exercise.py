#Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive. If below 18 give feedback to wait for the missing amount of years
age = int(input("Enter your age: "))
if age >= 18:
    print("You are old enough to drive.")
else:
    years_left = 18 - age
    print(f"You need to wait for {years_left} more years to drive.")

#Compare the values of my_age and your_age using if … else. Who is older (me or you)?
#  Use input(“Enter your age: ”) to get the age as input. 
# You can use a nested condition to print 'year' for 1 year difference in age,
#  'years' for bigger differences, and a custom text if my_age = your_age. 
my_age = 22
your_age = int(input("Enter your age: "))
if my_age > your_age:
    if my_age - your_age == 1:
        print("I am 1 year older than you.")
    else:
        print(f'I am {my_age - your_age} years older than you.')
elif my_age<your_age:
    if your_age - my_age == 1:
        print("you are 1 year older than me.")
    else:
        print(f'you are {your_age - my_age} years older than me.')

elif my_age == your_age:
    print("We are the same age.")

#Get two numbers from the user using input prompt.
#  If a is greater than b return a is greater than b,
#  if a is less b return a is smaller than b, else a is equal to b.

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
if a > b:
    print('a is greater than b')
elif a < b:
    print('a is smaller than b')
else:
    print('a is equal to b')

#level 2
#Write a code which gives grade to students according to theirs scores:
# 90-100, A
# 80-89, B
# 70-79, C
# 60-69, D
# 0-59, F

score = int(input("Enter your "))
if score >= 90 and score <= 100:
    print("your grade is A")
elif score >= 80 and score <= 89:
    print("your grade is B")
elif score >= 70 and score <=79:
    print("your grade is C")
elif score >= 60 and score <= 69:
    print("your grade is D")
elif score >= 0 and score <= 59:
    print("your grade is F")

#Get the month from user input then check if the season is Autumn, Winter, Spring or Summer
#  If the user input is: September, October or November, the season is Autumn.
#  December, January or February, the season is Winter.
#  March, April or May, the season is Spring.
#  June, July or August, the season is Summer.
month = input("Enter the month(First letter capitalized): ")
if month in ['September', 'October', 'November']:
    print("The season is Autumn.")
elif month in ['December','January','February']:
    print("The season is Winter.")
elif month in ['March','April','May']:
    print("The season is Spring.")
elif month in ['June','July','August']:
    print("The season is Summer.")

# fruits = ['banana', 'orange', 'mango', 'lemon']
# If a fruit doesn't exist in the list add the fruit to the list and print the modified list.
#  If the fruit exists print('That fruit already exist in the list')

fruits = ['banana','orange','mango','lemon']
fruit = input("enter a fruit name: ")
if fruit in fruits:
    print("That fruit already exists in the list.")
else:
    fruits.append(fruit)
    print("Modified list of fruits:", fruits)

#        person={
    # 'first_name': 'Asabeneh',
    # 'last_name': 'Yetayeh',
    # 'age': 250,
    # 'country': 'Finland',
    # 'is_married': True,
    # 'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    # 'address': {
    #     'street': 'Space street',
    #     'zipcode': '02210'
    # }
    # }
#Check if the person dictionary has skills key, if so print out the middle skill
#  in the skills list.
#Check if the person dictionary has skills key, if so check if the person has 
# 'Python' skill and print out the result.
#If a person skills has only JavaScript and React, print('He is a front end developer'), 
# if the person skills has Node, Python, MongoDB, print('He is a backend developer'), 
# if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), 
#  else print('unknown title') - for more accurate results more conditions can be nested!
#If the person is married and if he lives in Finland, print the information in the following format:
person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }
if 'skills' in person:
    skills = person['skills']
    middle_index = len(skills)//2
    middle_skill = skills[middle_index]
    print("Middle skill:", middle_skill)

if 'skills' in person:
    if 'Python' in person['skills']:
        print("The person has the 'Python' skill.")
    else:
        print("The person does not have the 'Python' skill.")

if 'is_married' in person and person['is_married'] and 'country' in person and person['address']['country'] == 'Finland':
    print(f'{person["first_name"]} {person["last_name"]} lives in {person["address"]["country"]}')