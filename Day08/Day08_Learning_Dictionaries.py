#dic is unordered mutable datatype containing {'key':'value'} pairs
empty_dic = {}
print(empty_dic)

empty = dict()
person = {'first_name':'keirthika',
          'last_name':'thulasidoss',
          'age':'22',
          'is_married': 'No',
          'skills':['python'',sql','fastapi'],
          'address':{'no':'28', 'street':'natarajan nagar','city':'thanjavur'}}
print(person)

print(len(person))
print(person['age'])
print(person.get('skills'))
print(person.get('country'))


person = {'first_name':'keirthika',
          'last_name':'thulasidoss',
          'age':'22',
          'is_married': 'No',
          'skills':['python'',sql','fastapi'],
          'address':{'no':'28', 'street':'natarajan nagar','city':'thanjavur'}}
person ['job_title'] = ['trainee']
person['skills'].append('HTML')
print(person)

person['last_name'] = ('T')
print(person)

print('age' in person)
print('apple' in person)

dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct.pop('key1')
print(dct)

dct.popitem()
print(dct)

del dct['key2']
print(dct)

#changing dic to lists
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(dct.items())

#clearing dic
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(dct.clear())

dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
del dct

dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct_two = dct.copy()
print(dct_two)

dct = {'fruit1': 'aaple','fruit2':'orange','fruit3':'berry','fruit4':'melon'}
dct1 = dct.values()
print(dct1)

