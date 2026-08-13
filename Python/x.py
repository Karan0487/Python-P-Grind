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
