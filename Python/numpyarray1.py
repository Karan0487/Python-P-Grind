import numpy as np
arr  = np.array([1,2,3,4,5])
print(arr)
print(np.__version__)
print(type(arr))
# To create an ndarray, we can pass a list, tuple or any array-like object into the array() method, and it will be converted into an ndarray:
arr2 = np.array((1, 2, 3, 4, 5),dtype='S')
print(arr2)
# Multiple Dimensions of An array
a = np.array((42,23))
b = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
print(a.ndim)
print(b.ndim)
c = np.array([1,2,3,4], ndmin=5)
print(c.ndim)
print (b[0,1,0])
# Array Slicing
print(arr[:2],arr[-3:],arr[::2])
print("3 D array splitting",b[0,0:,1:])
print(b.dtype)
e = np.array(['apple','banana','cherry'])
print(e.dtype)
arr2updt = arr2.astype('i')
print(arr2updt)
# Array Ownership
d = a.view()
print(c.base,d.base)
#Shape,Gives info about no of items each dimension
print(c.shape)


longarr = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16])
longarr2d = longarr.reshape (2,8)
longarr3d = longarr.reshape (2,2,4)
print(longarr2d)
print(longarr3d)
print(longarr.reshape(4, 4).base)
# to not have to calculate dimension put -1
longarrauto = longarr.reshape (1,-1,8)
print(longarrauto)
for x in longarr3d:
    print (x)
for x in longarr3d:
    for y in x:
        for z in y:
            print (z,end = " ")
#iterating using nditer,1 element skipped in 3rd Dimension
for x in np.nditer(b[:,:,::2],flags=['buffered'], op_dtypes=['S']):
    print(x, end = " ")
# to print index and value
for idx,x in np.ndenumerate(b):
    print (idx,x,end = ' ')
    