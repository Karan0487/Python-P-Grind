# basic syntax
tup1=("Tuple","is","not","changeable","and is permanent")
print(tup1)
print(len(tup1))
# to make tuple with single variable
singletuple= ("single",)
print (type(singletuple))
# all data types can be stored,boolean,interger,float,string
varioustuple = ("RED",98.54,True)
print (varioustuple)
print (type(varioustuple))
# accessing tuple,same as list
print (varioustuple[0]) # = print (varioustuple[-3])
print (varioustuple[0:3])
# conditional statement to check variable in tuple
if True in varioustuple:
    print("Yes,True is in tuple")
# to change/update tuple convert it to list,all list functions work then
tupletolist = list(varioustuple)
tupletolist[1] = ("Inserted")
varioustuple = tuple(tupletolist)
print (varioustuple)
# you can add tuple to tuple
def tupleadd():
    tup1=(1,2,3)
    tup2=(4,5,6)
    tup1+=tup2
    print (tup1)
tupleadd()
del (varioustuple)
# extracting variables from tuple,add * if less variables than tuple
tup_to_variable = (25,234,322)
a,b,c = tup_to_variable
print (a,b,c)
tup_to_x = (1,2,3,4,5,6)
x,y,*z = tup_to_x
print (z)
x1,*y1,z1 = tup_to_x
print (y1)
#loops work just like lists
fruits = ("apple","banana","orange")
i = 0
while i < len(fruits):
    print(fruits[i])
    i+=1
#addition,multiplication works like list
#additional functions
count()	# Returns the number of times a specified value occurs in a tuple
index()	# Searches the tuple for a specified value and returns the position of where it was found