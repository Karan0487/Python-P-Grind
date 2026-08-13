def quicksort(arr,low,high):
    if low < high:
        pivotindex = partition(arr,low,high)
        quicksort(arr,low,pivotindex-1)
        quicksort(arr,pivotindex+1,high)
def partition(arr,low,high):
    pivot = arr[high]
    i = low - 1
    for j in range(low,high):
        if arr[j] <= pivot:
            i+=1
            arr[i],arr[j]=arr[j],arr[i]
    arr[i+1],arr[high]=arr[high],arr[i+1]
    return i+1
arr = [4532,521,42,341,53,4635,234,42]
quicksort(arr,0,len(arr)-1)
print(arr)
def secondlargest(arr):
    max = 0
    for i in arr:
        if i > max:
            max = i
    max2 = 0
    for i in arr:
        if max > i and i > max2:
            max2 = i
    print(max2)
secondlargest(arr)
def sortedornot(arr):
    for i in range(len(arr)-1):
        if arr[i]>arr[i+1]:
            print("Unsorted")
    else:
        print("Sorted")
sortedornot(arr)
def removeduplicate(arr):
    i = 0
    while i < len(arr)-1:
        if arr[i]==arr[i+1]:
            del arr[i]
            i-=1
        else:
            i+=1
    print(arr)
arr2 = [1,1,1,2,2,2,3,4,4,4,4,5,5,5,5]
removeduplicate(arr2)
def movezerotoend(arr):
    j = -1
    for i in range(len(arr)):
        if arr[i] == 0:
            j=i
            break
    if j == -1:
        return 
    for i in range(j+1,len(arr)):
        if arr[i]!=0:
            arr[i],arr[j]=arr[j],arr[i]
            j+=1
def unionofsortedarrs(arr,arr2):
    hash = []
    i = len(arr)
    j = len(arr2)
    a = 0
    b = 0
    while i>a and j>b:
        if arr[a]<arr2[b]:
            hash.append(arr[a])
            a+=1
        elif arr[a]>arr2[b]:
            hash.append(arr2[b])
            b+=1
        else:
            hash.append(arr[a])
            a+=1
            b+=1
    while i>a:
        hash.append(arr[a])
        a+=1
    while j>b:
        hash.append(arr2[b])
        b+=1
    print(hash)
def missingnum(arr):
    n = len(arr)+1
    hash = [0] * (n+1)
    for i in range(n-1):
        hash[arr[i]] += 1
    for j in range(1,n+1):
        if hash[j] == 0:
            return j
    return -1


    