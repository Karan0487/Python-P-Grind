# Comprehension
Alphabet = ["A","B","C","D","E"]
evil_alpha = []
#for copying list
for x in Alphabet:
    evil_alpha.append (x)
print (evil_alpha)
# single line comprehension - default , all itmes meeting condition with true are accepted
evil_alpha_2 = [x for x in Alphabet if True]
print (evil_alpha_2)
#conditions for single line comprehension , false values are accepted,true removed
evil_alpha_3 = [ x for x in Alphabet if x != "B" ]
print (evil_alpha_3)
#copying a string with comprehension
evil_alpha_4 = [x for x in Alphabet]
print (evil_alpha_4)
# making lists using comprehension 
numlist = [ x for x in range (10)]
print (numlist)
numlist1 = [x for x in range (10) if x < 5]
print (numlist1)
#editing value/string using comprehension
lower_alpha = [x.lower() for x in Alphabet]
print (lower_alpha)
plusnumlist = [x+1 for x in numlist]
print (plusnumlist)
SDnumlist = ['SD' for x in numlist]
print (SDnumlist)
#print x if x not equal to B , if B replace with O
replace = [x if x != "B" else "O" for x in Alphabet]
print (replace)

# Sorting lists
#lists are sorted ascending by default,
fruits = ["orange", "mango", "kiwi", "pineapple", "banana"]
fruits.sort()
print(fruits)
marks = [23,14,22,12,43]
marks.sort()
print(marks)
# custom sort func,
# note:- this wont change values of list
def close_50(x):  
    return abs(x - 50)
nums = [99,43,67,87,54]
nums.sort(key = close_50)
print (nums)
# sorting is case sensitive capital before small 
fruits2 = ["banana", "Orange", "Kiwi", "cherry"]
fruits2.sort()
print(fruits2)
# to fix this we use key = str.lower,converting all upper to smaller then sorting
fruits2.sort(key=str.lower)
print(fruits2)
# reverse list
fruits2.reverse()
print(fruits2)
# copying list,no variances only different commands,direct writing 
# 1
mylist = fruits2.copy()
print(mylist)
# 2
mylist2 = list(mylist)
print(mylist2)
# 3 
mylist3 = mylist2[:]
print (mylist3)