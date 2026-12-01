a = 3
if a > 0:
    print("A is greater")
else :
    print("A is lesser")

#a = int(input("Enter a number: "))
a = 0
if a > 0:
    print("A is greater")
elif a == 0:
    print("A is equal")
else:
    print("A is lesser")

#a = int(input("Enter a number: "))
a = 3
print ("A is greater") if a > 0 else print("A is lesser")

a = 0
if a > 0:
    if a % 2 == 0:
        print('A is a positive and even integer')
    else:
        print('A is a positive number')
elif a == 0:
    print('A is zero')
else:
    print('A is a negative number')

a = 0
if a > 0 and a % 2 == 0:
    print( "A is a positive and even integer")

elif a > 0 and a % 2 != 0:
    print("A is a positive and odd integer")
elif a == 0:
    print("A is zero")
else:
    print("A is a negative number")

user = 'James'
access_level = 3
if user == 'admin' or access_level >= 4:
        print('Access granted!')
else:
    print('Access denied!')