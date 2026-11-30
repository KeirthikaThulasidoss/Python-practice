it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
#Find the length of the set it_companies
# Add 'Twitter' to it_companies
# Insert multiple IT companies at once to the set it_companies
# Remove one of the companies from the set it_companies
# What is the difference between remove and discard
print(len(it_companies))
it_companies.add('Twitter')
print(it_companies)

it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
new_it_companies = {'concerIDC','zoho','accenture','TCS'}
it_companies.update(new_it_companies)
print(it_companies)

it_companies.remove('Oracle')
print(it_companies)

#Level 2
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

#Join A and B
# Find A intersection B
# Is A subset of B
# Are A and B disjoint sets
# Join A with B and B with A
# What is the symmetric difference between A and B
# Delete the sets completely

print(A.union(B))
print(A.intersection(B))
print(A.issubset(B))
print(A.isdisjoint(B))
print(A.union(B))
print(B.union(A))
print(A.symmetric_difference(B))
del A 
del B

#/level 3
age = [22, 19, 24, 25, 26, 24, 25, 24]

#Convert the ages to a set and compare the length of the list and the set, which one is bigger?
# Explain the difference between the following data types: string, list, tuple and set
# I am a teacher and I love to inspire and teach people. How many unique words have been used in the sentence? Use the split methods and set to get the unique words.
ages = set(age)
print(ages)
print(len(age))
print(len(ages))
print("True:", len(age) > len(ages))

sentence ='I am a teacher and I love to inspire and teach people. How many unique words have been used in the sentence?'
words = sentence.split()
unique_words = set(words)

print(unique_words)
print(len(unique_words))