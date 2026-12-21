language = "python"
lst = list(language)
print(lst)

lst = [i for i in language]
print(type(lst))

numbers = [ i for i in range(11)]
print(numbers)

even_num = [ i for i in range(20) if i%2==0]
print(even_num)

odd_num = [ i for i in range(20) if i%2!=0]
print(odd_num)

num = [(i, i*i) for i in range(5)]
print(num)

sq_num = [i*i for i in range(5)]
print(sq_num)

numbers = [-8, -7, -3, -1, 0, 1, 3, 4, 5, 7, 6, 8, 10]
posi_eve_num = [i for i in numbers if i%2==0 and i>0]
print(posi_eve_num)

result = []
for i in range(5):
    result.append(i)
print(result)

for num in range(5):
    print(num)

list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [ number for row in list_of_lists for number in row]
print(flattened_list)  


#lambda functions
add_two_numbers = lambda a,b : a+b
print(add_two_numbers(2,5))

square = lambda x : x*x
print(square(4)) 

cube = lambda x : x*x*x
print(cube(3))

multi_variables = lambda x, y, z: x ** y -5 - z - x * 2
print(multi_variables(5,3,4))

#lambda function inside another function
def power(x):
    return lambda n: x**n

cube = power(2)(3)
print(cube)

