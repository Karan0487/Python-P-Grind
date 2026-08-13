def leastchar_strings(str):
    return min(str,key = lambda x:sum(len(i) for i in x))
strs = [['this', 'list', 'is', 'narrow'], ['I', 'am', 'shorter but wider']]
print(leastchar_strings(strs))
def sumsofk(nums,k):
    return sum(n for n in nums[:k] if len(str(abs(n)))>2)
def xmaxnums(nums,k): #manual loop
    x = nums[0]
    for i in nums:
        if i > x:
            x = i
    result = [x] # manual max function
    nums_dup = nums[:]
    nums_dup.remove(x)
    while len(result)!= k: 
        supposed_to_be_largest = nums_dup[0]
        for i in nums_dup:
            if supposed_to_be_largest < i:
                supposed_to_be_largest = i
        result.append(supposed_to_be_largest)
        nums_dup.remove(supposed_to_be_largest)
    return result
nums = [1, 2, 3, 4, 5, 5, 3, 6, 2] 
print(xmaxnums(nums,5))
def sumsdigit(nums):
    return sorted(nums,key=lambda x: sum(int(n) for n in str(x) if n != "-"))
def check10_999(nums):
    return all(nums[i] + 10 == nums[i+1] and nums[i] % 10 == 0 for i in range(len(nums)-1)) and len(set(nums)) == 100 
def bracket(str):
    final = []
    temp_str = ""
    for i in str.replace(" ",""):
        temp_str+=i
        if temp_str.count("(") == temp_str.count(")"):
            final.append(temp_str)
            temp_str = ""
    return final
str1 = '( ()) ((()()())) (()) ()'
print(bracket(str1))
def returnbelow100(nums):
    return [i for i in range(len(nums)) if nums[i] <= 100 ]
def drop(nums):
    return [i for i in range(1,len(nums)) if nums[i-1] > nums [i] ]
def zerotoone(nums):
    a = max(nums)
    b = min(nums)
    return [(i-b) / (a-b) for i in nums ]
def sum2dig(nums,k):
    return sum(i for i in nums[:k] if i >=100)
def sortdigitsum(nums):
    return sorted(nums, key=lambda x:sum(int(i) for i in str(abs(x))))
def sortdigitsum(nums):
    def digitsum(num):
        return sum(int(i) for i in str(abs(num)))
    for a in range(len(nums)):
        for b in range(len(nums)-1):
            if digitsum(nums[b]) > digitsum(nums[b+1]):
                nums[b],nums[b+1] = nums[b+1],nums[b]
    return nums
def evenpalindromes(x):
    return [i for i in range(0,x,2) if all( str(i)[i2]==str(i)[int(len(str(i)))-(1+i2)] for i2 in range(int(len(str(i))/2)))]
def unitprod(x):
    prod = 1
    for i in x:
        prod *= int(str(i)[-1])
    return prod
def validate_filename(name):
    return ["True" if f.split(".")[1] in [["txt"],["png"],["dll"]] and f[0].isalpha() and sum(c.isdigit for c in f) < 4
            else "no" for f in name]
def shift_x_toend(nums,x):
    for i in range(len(nums)):
        if nums[i] == x:
            newnum = nums[:i] + nums[i+1:] + [nums[i]]
            return newnum
def closest_indices_pair(nums):
    smallest = float('inf')
    index = []
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if abs(nums[i]-nums[j]) < smallest:
                smallest = abs(nums[i]-nums[j])
                index = [i,j]
    return sorted(index)
def sum03num(nums):
    index = []
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            for k in range(j+1,len(nums)):
                if nums[i]+nums[j]+nums[k]==0:
                    return [i,j,k]
    return []
def sum3num_hm(nums):
    l = len(nums)
    hm = {}
    for i in range(l):
        for j in range(i+1,l):
            difference = -(nums[i]+nums[j])
            if difference in hm:
                return [i,hm[difference],j]
            hm[nums[j]] = j
    return[]
def sum3num_leftright(nums):
    nums = sorted(nums, lambda x:x[1])
    l = len(nums)
    for i in range(l-2):
        left = i+1
        right = l-1
        if nums[i]+nums[left]+nums[right]<0:
            left+=1
        elif nums[i]+nums[left]+nums[right]:
            pass
def selection_sort(arr):
    x=len(arr)
    for i in range(x):
        minm = i
        for j in range(i+1,x):
            if arr[minm]>arr[j]:
                minm = j
        arr[minm],arr[i]=arr[i],arr[minm]
    return arr
list1 = [4,1234,134,1,413,134,2345,245]
print(selection_sort(list1))