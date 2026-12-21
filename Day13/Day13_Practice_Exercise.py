#Filter only negative and zero in the list using list comprehension
#numbers = [-4, -3, -2, -1, 0, 2, 4, 6]

numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
specific_num = [i for i in numbers if i<=0]
print(specific_num)

#Flatten the following list of lists of lists to a one dimensional list :
list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flatten_list = [number for row in list_of_lists for number in row]
print(flatten_list)

#Using list comprehension create the following list of tuples:
result = [(i,i**0,i**1,i**2,i**3,i**4,i**5 )for i in range(11)]
print(result)

#Flatten the following list to a new list:
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
result = [[country.upper(), country[:3].upper(), capital.upper()]
          for row in countries
          for country, capital in row]

print(result)

#Change the following list of lists to a list of concatenated strings:
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], 
         [('Donald', 'Trump')], [('Bill', 'Gates')]]

result = [ first + ' ' + last
          for row in names
          for first, last in row]
print(result)

#Write a lambda function which can solve a slope or y-intercept of linear functions.
slope = lambda x1,y1,x2,y2:(y2-y1)/(x2-x1)
print(slope(2,4,4,6))