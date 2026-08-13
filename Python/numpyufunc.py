# Ufuncs are universal functions
import numpy as np
#without ufunc
x = [1,2,3,4]
y = [5,6,7,8]
z = []
for i,j in zip(x,y):
    z.append (i+j)
print(z)
#with ufunc
z = []
z = np.add(x,y)
print(z)
# making own ufunc function
def myadd(x,y):
    return x+y
myadd=np.frompyfunc(myadd,2,1) # syntax frompyfunc(function_name,no. of inputs,no. of outputs)
print(myadd(x,y))
# to check if ufunc
print(type(myadd))
print(type(np.concatenate))
if type(myadd) == np.ufunc:
    print('True')
else:
    print('False')
arr1 = np.array([10,11,12,13,14])
arr2 = np.array([20,19,18,17,16])
newarr1 = np.add(arr1,arr2)
print('add: ',newarr1)
arr3 = np.array([6,7,8,9,10])
newarr2 = np.subtract(newarr1,arr3)
print('subtract: ',newarr2)
arr4 = np.array([1,2,3,4,5])
newarr3 = np.multiply(newarr2,arr4)
print('multiply: ',newarr3)
# np.divide,np.power,np.mod/np.remainder,np.absolute work same way
arr5 = np.array([7,7,7,7,7])
# returns quotient , remainder seperately
newarr4 = np.divmod(newarr3,arr5)
print('dividend, remainder respectively: ',newarr4)
#rounding decimals
#trunc/fix()
x = np.trunc([-3.1,7.89])
print('Trunc/Fix: ',x)
#around syntax (float,no. of decimal)
x = np.around([3.3523,4]) 
print('Around: ',x)
#floor,rounds to lowest integer
x = np.floor([23.42,-34.231])
print('Floor: ',x)
#ceil,rounds to highest integer
x = np.ceil([23.42,-34.231])
print('Ceil :',x)

#log
arr = np.arange(1, 10)
print('Log :',np.log2(arr))
#for log e 
print('Log e :',np.log(arr))
#using frompyfunc
from math import log
nplog = np.frompyfunc(log,2,1)
print('Frompy, Log 10 100 :', nplog(100,10))

#summations
x = np.array([1,2,3,4,5])
y = np.array([6,7,8,9,10])
newarr = np.add(x,y) # for 
print('Add : ',newarr)
newarr = np.sum([x,y])
print('Sum :',newarr)
newarr = np.sum([x, y], axis=1)
print('Sum in 1st axis :',newarr)
newarr = np.cumsum([x]) # like fibonacci
print('Cumsum :',newarr)

#product
newarr = np.prod([x,y],axis = 1)
print('Product in axis 1 :',newarr)
newarr = np.cumprod([x,y]) # fibonacci multiplication
print('Cumulative Product :',newarr)

#difference
arr = np.array([10, 15, 25, 5])
newarr = np.diff(arr)
print('Difference :',newarr)
newarr = np.diff(arr,n=2)
print('Difference 2 times :',newarr)

#lcm,gcd
n1 = 4
n2 = 6
x = np.lcm(n1,n2)
print('LCM :',x)
x = np.lcm.reduce(arr)
print('LCM using ufunc for array :',x)
arr = np.arange(1,11)
x = np.lcm.reduce(arr)
print ('LCM Range 1 to 10 :',x)
# for gcd
x = np.gcd(n1,n2)
print ('GCD :',x)

#Trigo
x = np.sin(np.pi/2)
print('Sin Pi/2 :', x)
rr = np.array([np.pi/2, np.pi/3, np.pi/4, np.pi/5])
x = np.sin(rr)
print('Sin Array :',x)
# convert degree to rad
r = np.array([30,60,90,120,180])
x = np.deg2rad(r)
print ('Degree To Radian :',x)
r = np.array([np.pi/2,np.pi,1.5*np.pi,2*np.pi])
x = np.rad2deg(r)
print ('Rad to Degree :',x)
# Getting Angles From Values
arr = np.array([1,0,-1])
x = np.arcsin(arr)
y = np.rad2deg(x)
print ('Sin^-1(1) :',y)
# Hypotenuse
b = 4 
p = 3
x = np.hypot(b,p)
print('Hypotenuse 3,4 :',x)
# All Above work with sinh as well

# Sets
arr = np.array([0,0,1,1,1,2,3,3,4,5,5,5,6])
x = np.unique(arr)
print ('Repeated to Single Set :',x)
# Union , Duplicates Removed , All Unique from Both sets
x = np.array([1,2,3,4,5,6,7])
y = np.array([4,5,6,7,8,9])
z = np.union1d(x,y)
print('Union :',z)
# Intersection,Only Duplicates
z = np.intersect1d(x,y,assume_unique=True)
print('Intersection: ',z)
# Difference,Common Items Removed From Set 1 
newarr = np.setdiff1d(x,y, assume_unique=True)
print('Difference :',newarr)
# Symmetric Difference,Common Items Removed From Both Sets
newarr = np.setxor1d(x,y, assume_unique=True)
print('Symmetric Difference :',newarr)
