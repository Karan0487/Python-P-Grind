# Seperate group of brackets and remove spaces
def bracket(x):
    el = []
    s2 = ""
    for s in x.replace(' ',''):
        s2 += s
        if s2.count('(') == s2.count(')'):
            el.append(s2)
            s2 = ""
    return el
combined = '( ()) ((()()())) (()) ()'
print(bracket(combined))
def spacecomma(x):
    import re
    y = re.split(r"([ ,]+)",x)
    return (y[::2],y[1::2])
s = "W3resource Python, Exercises."
print("Original string:", s)
print("Split the said string into 2 lists: words and separators:")
print(spacecomma(s))
# Booleans
def diff_4bool(nums):
    return ([nums[i] != nums[i+1] for i in range(len(nums)-1)] and len (set(nums)) == 4)
nums = [1, 2, 3, 3, 1, 2, 3, 3, 1, 2, 3, 3, 1, 2, 3, 3]
print(diff_4bool(nums))
def uptonumber(x):
    return ' '.join(map(str,range(x+1)))
print(uptonumber(10))
#nested list comprehension
def matrixfind(Matrix,Indice):
    return [[i,j] for i,row in enumerate(Matrix) for j,n in enumerate(row) if n==Indice]
M = [[1, 3, 2, 32, 19], [19, 2, 48, 19], [], [9, 35, 4], [3, 19]]
N = 19
print(matrixfind(M,N))
import math
def checkprime(x):
    list1 = []
    for i in x:
        r = True
        if i <= 2:
            list1.append(True)
            continue
        if i % 2 == 0:
            list1.append(False)
            continue
        for d in range(3,int(math.sqrt(i))+1,2):
            if i % d == 0:r = False
        list1.append(r)
    return(list1)
nums345 = [1,2,3,4,5,6,7,8]
print(checkprime(nums345))
def maxielement(x):
    rang = []
    maxm = []
    for i in range(len(x)):
        rang.append(x[i])
        z = max(rang)
        maxm.append(z)
    return maxm
hood = [0, -1, 3, 8, 5, 9, 8, 14, 2, 4, 3, -10, 10, 17, 41, 22, -4, -4, -15, 0]
print(maxielement(hood))
def asciivalsum(x):
    return sum(map(ord,filter(str.isupper,x)))
randoletter = "PytHon ExerciSE"
print(asciivalsum(randoletter))
def decimalcomma(x):
    return max(float(i.replace(",",".")) for i in x)
nums292398 = ["100", "102,1", "101.1"]
print(decimalcomma(nums292398))
def sums_(x):
    hm1 = {}
    for i in range(len(x)):
        y = -x[i]
        if y in hm1:
            return i,hm1[y]
        hm1[x[i]] = i
num2423 = [1, -4, 6, 7, 4]
print(sums_(num2423))
