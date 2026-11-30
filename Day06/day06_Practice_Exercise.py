# Create an empty tuple
# Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)
# Join brothers and sisters tuples and assign it to siblings
# How many siblings do you have?
# Modify the siblings tuple and add the name of your father and mother and assign it to family_members

tpl = tuple()
print(tpl)

brothers = ('ram','shyam','arun')
sisters = ('geetha','seetha')
siblings = brothers + sisters
print(siblings)
print(len(siblings))

#modification
fam = list(siblings)
mother = ['latha']
father = ['suresh']
fam_members = mother + father + fam
print(fam_members)

#Unpack siblings and parents from family_members
print(fam)
print(mother)
print(father)

#Create fruits, vegetables and animal products tuples. Join the three tuples and assign it to a variable called food_stuff_tp.
# Change the about food_stuff_tp tuple to a food_stuff_lt list
# Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list.
# Slice out the first three items and the last three items from food_stuff_lt list
# Delete the food_stuff_tp tuple completely

fruits = ('banana','apple','strawberry')
veges = ('carrot', 'beans','beetroot')
animal_products = ('meat','milk','paneer')
food_stuff_tp = fruits + veges + animal_products
print(food_stuff_tp)

food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt)

slice1 = food_stuff_lt[-5]
print(slice1)

slice_first_3 = food_stuff_lt[0:3]
print(slice_first_3)

slice_last_3 = food_stuff_lt[-3:]
print(slice_last_3)

del food_stuff_lt

#Check if an item exists in tuple:
# Check if 'Estonia' is a nordic country
# Check if 'Iceland' is a nordic country
# nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print ('Estonia'in nordic_countries)
print('Iceland' in nordic_countries)