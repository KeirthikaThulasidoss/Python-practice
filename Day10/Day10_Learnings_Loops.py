count = 0
while count < 5:
    print(count)
    count = count + 1

else:
    print(count)

# for i in range(0,10):
#     print(i)

# for i in range(5):
#     print("hello buddy")

count = 0
while count < 5:
    print(count)
    count += 1
    if count == 3:
        break

count = 0
while count < 5:
    # count += 1
    if count == 3:
        count = count + 1
        continue
    print(count)
    count += 1

#using loop for list 
numbers = [0,1,2,3,4,5]
for number in numbers:
    print(number)

#using for loop on string
language = 'python'
for letters in language :
    print(letters)

for i in range(len(language)):
    print(language[i]) #index based iteration

#using gor loop on tuple
numbers = (0,1,2,3,4,5)
for i in numbers:
    print(i)

#using for loop on dict
person = { 'first_name':'Keirthika', 'last_name':'thulasidoss',
                 'blood_grp':'B+ve', 'city':'thanjavur',
                 'phone':'77082xxxxx', 'is_married': False ,
                 'address': {'street':'28,Natarajan Nagar',
                             'zipcode':'613005'}}
for key in person:
    print(key)

for key , value in person.items():
    print ( key , value )

#using for loop on set
it_companies = {'Facebook','Google','Accenture','Oracle','Myntra'}
for company in it_companies:
    print(company) #prints all the companies listed in the set in random order

# break and continue part 2
numbers = (0,1,2,3,4,5)
for i in numbers:
    print(i)
    if i == 3:
     break

numbers = (0,1,2,3,4,5)
for i in numbers:
    print(i)
    if i == 4:
     continue

numbers = (0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number == 3:
        continue
    print('Next number should be ', number + 1) if number != 5 else print("loop's end") # for short hand conditions need both if and else statements
print('outside the loop')

#Range Function
lst = list(range(10))
print(lst)

lst1 = list(range(1,20,3))
print(lst1)

lst2 = set(range(12))
print(lst2)

lst3 = set(range(2,30,4))
print(lst3)

lst = list(range(22,4,-2))
print(lst)

#simple 
for numbers in range (12):
    print(numbers)

#Nested for Loop 
person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_marred': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

for key in person:
    if key == 'skills':
        for skill in person['skills']:
            print(skill)

#For else 
for i in range(8):
    print(i)
else:
    print('Loop ends at ', i)
#usage of pass statement
for i in range(5):
    pass #it doesn't execute 