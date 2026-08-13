# Frozen set
x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))
# Additional Functions
# Subset
set1={1,2,3}
set2={1,2,3,4}
x = set1.issubset(set2) # OR set1 <= set2
print ("proper subset:",set1 < set2)
print ("subset:",x)
# Superset
y = set2.issuperset(set1)
print ("proper Superset:",set2 > set1)
print ("superset:",y)
