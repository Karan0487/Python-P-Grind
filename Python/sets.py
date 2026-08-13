# In set,you cant change variable values,you can remove and add new items,no duplicates
setofgcmembers = {"markass","grim","venkyy","amba",True,"cel"}
setofgcmembers.add("fantasty")
print(setofgcmembers)
# can put any type of variable in set
print (type(setofgcmembers))
setof_inactive_gcmembers = set(("bantaicalifornia","badmoshnath","secretrix","gaumata"))
print (setof_inactive_gcmembers)
allgcmembers = set()
bots = ['jockie_music','atul ai']
# list + works as well as update function
allgcmembers.update(setofgcmembers)
allgcmembers.update(setof_inactive_gcmembers)
print (allgcmembers)
# list added to tuple,variables convert to tuple
allgcmembers.update(bots)
print (allgcmembers)
#removing 
# Note: If the item to remove does not exist, remove() will raise an error.
allgcmembers.remove("secretrix")
print (allgcmembers)
# Note: If the item to remove does not exist, discard() will NOT raise an error.
allgcmembers.discard("gaumata")
print (allgcmembers)
# pop randomly removes an element
ban=allgcmembers.pop()
print(ban)
del allgcmembers
#print (allgcmembers) #deletes the whole set without a trace
setofgcmembers.clear() # empties a set
print (setofgcmembers)
for x in bots:
    print (x)
# joining sets
def union1():
    set1 = {"a", "b", "c"}
    set2 = {1, 2, 3}
    set3 = {"John", "Elena"}
    set4 = {"apple", "bananas", "cherry"}
    myset = set1.union(set2, set3, set4)
    print(myset)
union1()
def barsymbol():
    set1 = {"a", "b", "c"}
    set2 = {1, 2, 3}
    set3 = {"John", "Elena"}
    set4 = {"apple", "bananas", "cherry"}
    myset = set1|set2|set3|set4 , # set1 |= set2|set3|set4 for update 
    print (myset)
barsymbol()
# union() and update() methods joins all items from both sets,will exclude duplicate items.
# union allows lists or tuples to be added, | only sets
# intersection() method keeps ONLY the duplicates.
def andsymbol():
    set1 = {"apple", "banana", "cherry"}    
    set2 = {"google", "microsoft", "apple"}
    set3 = set1 & set2
    print(set3)
    set1.intersection_update(set2)
    print(set1) # same as set1 = set1 & set2
andsymbol()
# you can use & for intersection but only works on sets,intersection lists and tuples
# difference() method keeps the items from the first set that are not in the other set(s).
def diff():
    set1 = {"apple", "banana", "cherry"}
    set2 = {"google", "microsoft", "apple"}
    set3 = set1 - set2
    print(set3)
    set1.difference_update(set2)
    print(set1)
diff()
# - works only on sets,difference everything else
# symmetric_difference() method keeps all items EXCEPT the duplicates.
def sym_diff():
    set1 = {"apple", "banana", "cherry"}
    set2 = {"google", "microsoft", "apple"}
    set3 = set1.symmetric_difference(set2)
    set1 = set1 ^ set2
    print(set3)
    print(set1)
sym_diff()
# ^ sets , symmetric difference everything else
# syntax for above is set1 = set1.function(set2)

# Frozen set
def frozset():
    x = frozenset({"apple", "banana", "cherry"})
    print(x)
    print(type(x))
frozset()
# Additional Functions

# Sub,Superset
def sub_superset():
    set1={1,2,3}
    set2={1,2,3,4}
    x = set1.issubset(set2) # OR set1 <= set2
    print ("proper subset:",set1 < set2)
    print ("subset:",x)
    # Superset
    y = set2.issuperset(set1)
    print ("proper Superset:",set2 > set1)
    print ("superset:",y)
sub_superset()
# Intersecton Boolean, Return True if no items in set x is present in set y:
def intersectbool():
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "facebook"}
    z = x.isdisjoint(y)
    print(z)
intersectbool()