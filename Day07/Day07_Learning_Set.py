st = {'fruits','veges','dairy','choco','pastry'}
print(st)
print(len(st))

#checking items
print('dairy'in st)

st = {'fruits','veges','dairy','choco','pastry'}
st.add('juice')
print(st) #set do not maintain order

#adding multiple items using update()
st = {'fruits','veges','dairy','choco','pastry'}
st.update(['shakes','smoothies'])
print(st)

fruits = {'apple','orange','mango'}
veges = {'beans','carrot'}
fruits.update(veges)
print(fruits)

#removing item from a set
st = {'fruits','veges','dairy','choco','pastry'}
st.remove('veges')
print(st)

#pop() removes random item from set
st = {'fruits','veges','dairy','choco','pastry'}
st.pop()
print(st)

#clearing items
st = {'fruits','veges','dairy','choco','pastry'}
st.clear()
print(st)

#deleting a complete set
fruits = {'banana', 'orange', 'mango', 'lemon'}
print(fruits)
del fruits

#converting list to set
fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits)
lst=set(fruits)
print(lst)

#joining two sets , we use union
st1 ={1,2,3,4}
st2 ={5,6,7}
st3 = st2.union(st1)
print(st3)
st4 = st1.union(st2)
print(st4)

#update(), inserts a set into a set
st1= {12,23,34}
st2= {45,56,67}
st1.update(st2)
print(st1)

#intersection returns values which are available i both the set (&)
st1 = { 'apple', 'orange','carrot','beans','mango'}
st2 = {'mango','lytche','beans'}
print(st1.intersection(st2))

#checking subset and superset
# Subset → "Is everything in me present in the other set?"
#  Superset → "Do I contain everything from the other set?"
st1 = { 'apple', 'orange','carrot','beans','mango'}
st2 = {'mango','beans'}
print(st1.issubset(st2))
print(st1.issuperset(st2))

print(st2.issubset(st1))
print(st2.issuperset(st1))

#checking difference 
st1 = { 'apple', 'orange','carrot','beans','mango'}
st2 = {'mango','beans'}
print(st1.difference(st2))
print(st2.difference(st1))

#symmetric difference , returns all the items from both the set except the item which are common
st1 = { 'apple', 'orange','carrot','beans','mango'}
st2 = {'mango','beans','melon'}
print(st1.symmetric_difference(st2))
print(st2.symmetric_difference(st1))

even = {2,4,6,8,10}
odd = {1,3,5,7,9}
print(even.isdisjoint(odd))

word1 = {'d','r','a','g','o','n'}
word2 = {'p','y','t','h','o','n'}
print(word1.isdisjoint(word2)) # False cuz common letters are there 

