import numpy as np
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])
arr3 = np.array([1,2,3])
arr4 = np.array([4,5,6])
a = np.concatenate((arr1, arr2), axis=1)
print(a)
#to stack in given axis
b = np.stack((arr3,arr4),axis=1)
print(b)
#To stack in rows
c = np.hstack((arr3,arr4))
print(c)
#To stack in column
d = np.vstack((arr3,arr4))
print(d)
#Stack in 3D
e = np.dstack((arr3,arr4))
print(e)
#split() also works but uneven distribution doesnt work
f = np.array_split(c, 4)
print(f)
print(f[1])
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15], [16, 17, 18]])
newarr = np.array_split(arr, 3, axis=1)
print(newarr)
newarr2 = np.vsplit(arr,2)
print(newarr2)
#searching 
arr5 = np.array([23,314,5245,465,356,4243,4])
x = np.where(arr5%2 == 0)
print(x)
#search sorted
sortarr = np.array([0,1,2,3,4,5,6,7,8])
y = np.searchsorted(sortarr,3)
print (y)
z = np.searchsorted(sortarr,[2,5,7],side='right')
print (z)
tosrtarr = np.array([[2,8,3,6,3],[7,2,9,1,5]])
srted = np.sort(tosrtarr)
print (srted)
filter_arr1 = arr5 > 42

newarr = arr5[filter_arr1]

print(filter_arr1)
print(newarr)

arr = np.array([1, 2, 3, 4, 5, 6, 7])

# Create an empty list
filter_arr = []

# go through each element in arr
for element in arr:
  # if the element is completely divisble by 2, set the value to True, otherwise False
  if element % 2 == 0:
    filter_arr.append(True)
  else:
    filter_arr.append(False)

newarr3 = arr[filter_arr]

print(filter_arr)
print(newarr3)