#Iterate 0 to 10 using for loop, do the same using while loop.
for i in range(11):
    print(i)

count = 0
while count == 10:
    print(count)

#Iterate 10 to 0 using for loop, do the same using while loop.
for i in range(10,-1,-1):
    print(i)

count = 10
while count >= 0:
    print(count)
    count -= 1

#Write a loop that makes seven calls to print(), so we get on the output the following triangle:
  #
  ##
  ###
  ####
  #####
  ######
  #######

for i in range (1,8):
 print('#' * i)

#Use nested loops to create the following:
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
 for row in range(8):
    for col in range(8):
        print("#", end=" ")
    print()

#Iterate through the list, ['Python', 'Numpy','Pandas','Django', 'Flask']
#  using a for loop and print out the items.

skill = ['Python', 'Numpy','Pandas','Django', 'Flask'] 
for skills in skill:
   print(skills)

#Use for loop to iterate from 0 to 100 and print only even numbers
for i in range(0,100,2):
   print(i)

#Use for loop to iterate from 0 to 100 and print only odd numbers
for i in range(101):
   if i%2 != 0:
    print(i)

#Use for loop to iterate from 0 to 100 and print the sum of all numbers.
#The sum of all numbers is 5050.
total = 0
for i in range(101):
   total += i
   print('Sum of all numbers is ', total)

#Use for loop to iterate from 0 to 100 and print the sum of all evens and the sum of all odds.
# The sum of all evens is 2550. And the sum of all odds is 2500.
even = 0
odd = 0
for i in range (101):
   if i%2 == 0:
      even += i
      print('The sum of all even is ', even)
   elif i%2 != 0:
      odd += i
      print('The sum of all odds is', odd)

# This is a fruit list, ['banana', 'orange', 'mango', 'lemon'] reverse the order using loop.
fruits = ['banana', 'orange', 'mango', 'lemon']

for i in range(len(fruits) - 1, -1, -1):
    print(fruits[i])

reversed_list = []
fruits = ['banana','orange','mango','lemon']

for i in range(len(fruits) -1, -1, -1):
   reversed_list.append(fruits[i])
   print(reversed_list)