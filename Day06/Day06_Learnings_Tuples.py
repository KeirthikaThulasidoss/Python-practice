#creating tuple
empty_tuple = ()
print(empty_tuple)

empty_tuple = tuple()
print(empty_tuple)

tpl = ('black', 'blue','pink','orange','green')
print(tpl)

fruits = ('apple','orange','avocado','berry')
print(fruits)
print(len(fruits))

#to find the index
tpl = ('black', 'blue','pink','orange','green')
first_color = tpl[0]
print('First color:' ,first_color)

#positive sliv=cing
sliced = tpl[1:4]
print(sliced)

#negative slicing
tpl = ('black', 'blue','pink','orange','green')
sliced1 = tpl[-5:-1]
print(sliced1)

#changing tuples into list
tpl = ('black', 'blue','pink','orange','green')
lst = list(tpl)
print(lst)

#checking items in tuple
tpl = ('black', 'blue','pink','orange','green')
print('violet' in tpl)
print('pink' in tpl)

#joining two tuples
tpl1 = ('black', 'blue','pink','orange','green')
tpl2 = ('red','white','maroon')
colours = tpl1 + tpl2
print(colours)

#deleting tuples
#NOTE: it is not possible to delete single item but whole tuple can be deleted
tpl = ('black', 'blue','pink','orange','green')
del tpl
