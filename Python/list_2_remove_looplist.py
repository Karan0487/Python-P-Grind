# to remove specific keywords
tl1 = ["apple", "banana", "cherry", "banana", "kiwi"]
tl1.remove("banana")
print(tl1)
# to remove by position in list
tl2 = ["apple", "banana", "cherry"]
tl2.pop(1)
print(tl2)
tl3 = ["apple", "banana", "cherry"]
del tl3[0]
print(tl3)
del tl3 
#to just empty a list without actually deleting it
tl4 = ["apple", "banana", "cherry"]
tl4.clear()
print(tl4)
#Looping in python 
tl5 = ["A","B","C"]
for x in tl5:
    print(x)
tl6 = ["apple", "banana", "cherry"]
print (len(tl6))
for i in range(len(tl6)):
  print(tl6[i])
p = 0 
while p < len(tl6):
    print(tl6[p])
    p=p+1
#single line loop for printing whole loop
[print(x) for x in tl6]
