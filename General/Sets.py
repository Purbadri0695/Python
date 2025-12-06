
e = set() #Don't use s = {} as it will create an empty dictionary
s = {1, 5, 32, 5, 5, "Harry"}
print(s, type(s))

s.add(566)
print(s, type(s))
s.remove(1)
print(s, type(s))