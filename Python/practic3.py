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
def numappearonce(arr):
    for i in arr:
        num=i
        count=0
        for j in arr:
            if j == num:
                count+=1
        if count == 1:
            return num
arr = [23,23,22,22,21]
print(numappearonce(arr))
def numappearonce2(arr):
    x=max(arr)
    hash = [0] * (x+1)
    for i in arr:
        hash[i]+=1
    for i in range(len(hash)):
        if hash[i] == 1:
            return i
def subarray(arr,k):
    n = len(arr)
    maxlen = 0
    left = 0
    right = 0
    sum = arr[0]
    while right < n:
        while left <= right and sum > k:
            sum -= arr[left]
            left += 1
        if sum == k:
            maxlen = max(maxlen,right-left+1)
        right += 1
        if right < n:
            sum += arr[right]
    return maxlen
def subarraynegative(arr,k):
    n = len(arr)
    hm = {}
    sum = 0
    maxlen = 0
    for i in range(n):
        sum = arr[i]
        if k-sum == 0:
            maxlen = i+1
        else:
            if sum-k in hm:
                maxlen = max(maxlen,i-hm[sum-k])
            else:
                hm[sum]=i
    return maxlen
arr = [23,34,-11,-12]
def twosum(arr,sum):
    hm = {}
    target = sum
    for i in range(len(arr)):
        if target-arr[i] in hm:
            return hm[target-arr[i]] , i
        hm[arr[i]]=i
    return -1
def zeroonetwo(arr):
    low,mid,high=0,0,len(arr)-1
    while mid <= high:
        if arr[mid]==0:
            arr[low],arr[mid]=arr[low],arr[mid]
            low +=1
            mid +=1
        elif arr[mid] == 1:
            mid +=1
        else:
            arr[mid],arr[high]=arr[high],arr[mid]
            high -=1
def permutation(arr):
    if len(arr)==0:
        yield []
    for i in range(len(arr)):
        firstel = arr[i]
        remaining = arr[:i] + arr[i+1:]
        for p in permutation(remaining):
            yield [firstel] + p
def leader(arr):
    leaders = []
    cache = []
    maxm = arr[-1]
    leaders.append(arr[len(arr)-1])
    for i in range(len(arr)-2,-1,-1):
        if arr[i]>maxm:
            leaders.append(arr[i])
            maxm = arr[i]
    leaders.reverse()
    return leaders
nums = [10, 22, 12, 3, 0, 6]
print(leader(nums))
        