cities = {"surat", "ahmedabad", "vadodara","mumbai","chennai"}
cities2 = {"chennai","delhi","kolkata",}
# print(cities.union(cities2))
# # cities3 = cities.update(cities2)
# # print(cities3)
# print(cities.intersection(cities2))
# print(cities.symmetric_difference(cities2))
# print(cities.difference(cities2))
# print(cities.isdisjoint(cities2))
# print(cities.issuperset(cities2))
# print(cities.issubset(cities2))
# cities.add("hariyanna")
# print(cities)


# ye error deta hai
cities.remove("surat")

# ye error nnahi deta hai
cities.discard("surat")

# set me koi item nikal jata hai
item = cities.pop()
print(cities)
print(item)

# del se pura set nikal jata hai
del cities

# if-else
if "surat" in cities2:
    print("yes")
else:
    print("no")