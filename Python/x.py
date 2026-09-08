nums=list(map(int,input().split()))
target = int(input())
hm = {}
for i in range(len(nums)):
    hm[nums[i]] = i
for i in range(len(nums)):
    x = target - nums[i]
    if x in hm and hm[x] != i:
        print (i, hm[x])
print(hm)
def pascaltriangle():
    n = 5
    arr = []
    for i in range(n):
        row = [1] * (i+1)
        for j in range(1,i):
            row[j] = arr[i-1][j-1] + arr[i-1][j]
        arr.append(row)
    return arr
print(pascaltriangle())
def sum0subarray(arr):
    maxm = 0
    sum_idx = {}
    s = 0
    for i,val in enumerate(arr):
        s+=val
        if s == 0:
            max = i+1
        elif s in sum_idx:
            maxm=max(maxm,i-sum_idx[s])
        else:
            sum_idx[s]=i
        