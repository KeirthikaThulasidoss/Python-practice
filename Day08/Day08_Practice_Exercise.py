# Create an empty dictionary called dog
# Add name, color, breed, legs, age to the dog dictionary

dog = {}
print(dog)

dog = {'name':'mani','color':'brown','breed':'german','legs':'5','age':'2.5'}
print(dog)

#Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary
# Get the length of the student dictionary
# Get the value of skills and check the data type, it should be a list
# Modify the skills values by adding one or two skills
# Get the dictionary keys as a list
# Get the dictionary values as a list
# Change the dictionary to a list of tuples using items() method
# Delete one of the items in the dictionary
# Delete one of the dictionaries

student = {'first_name':'Arjun','last_name':'das','gender':'male','age':'29','marita status':'single','skills':'[acting, dancing, singing, playing drums]',
           'country':'india','address':'{no : 123, muthuraj nagar, ambedkar street, chennai}'}
print(len(student))
print(type(student))
print(student['skills'])
print(type('skills'))

# student['skills'].append('sleeping')
# print(student)

print(student.items())
values = student.values()
print(values)

del (student)