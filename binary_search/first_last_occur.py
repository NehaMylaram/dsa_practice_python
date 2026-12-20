arr=[2,4,6,8,8,8,11,13]
# first and last occuring index
# return a pair of first and last occuring index

#brute approach  TC-O(n) SC-O(1)
def occur(arr,target):
    first=-1
    last=-1
    for i in range(len(arr)):
        if arr[i]==target:
            if first==-1:
                first=i
            last=i
    return [first,last]
print(occur(arr,8))

#first and last occurance of every element in an array
def occur1(arr):
    dic={}
    for i in range(len(arr)):
        if arr[i] in dic:
            continue
        first=i
        last=i
        for j in range(i+1,len(arr)):
            if arr[i]==arr[j]:
                last=j
        dic[arr[i]]=[first,last]
    return dic
print(occur1(arr))


# better TC 2*O(logn)  SC-O(1)
def occur2(arr,target):
    # lower bound and uppebound implementation
    # lower bound = first occurance index
    # upper bound -1 = last occurance index
    def lower_bound(arr,target):
        low=0 
        high=len(arr)-1
        while low<high:
            mid=(low+high)//2
            if arr[mid]>=target:
                first=mid
                high=mid-1
            else:
                low=mid+1
        return first
    def upper_bound(arr,target):
        low=0
        high=len(arr)-1
        while low<high:
            mid=(low+high)//2
            if arr[mid]>target:
                last=mid
                high=mid-1
            else:
                low=mid+1
        return last
    first=lower_bound(arr,target)
    last=upper_bound(arr,target)
    if first==len(arr) or arr[first]!=target:
        return [-1,-1]
    return [first,last-1]
print("using lb and ub:",occur2(arr,8))

# optimal 
# binary search code
def occur3(arr,target):
    def firstoccur(arr,target):
        first=-1
        low=0
        high=len(arr)-1
        while low<=high:
            mid=(low+high)//2
            if arr[mid]==target:
                first=mid
                high=mid-1
            elif arr[mid]<target:
                low=mid+1
            else:
                high=mid-1
        return first
    def lastoccur(arr,target):
        last=-1
        low=0
        high=len(arr)-1
        while low<=high:
            mid=(low+high)//2
            if arr[mid]==target:
                last=mid
                low=mid+1
            elif arr[mid]<target:
                low=mid+1
            else:
                high=mid-1
        return last
    first=firstoccur(arr,target)
    last=lastoccur(arr,target)
    return [first,last]
print("optimal:",occur3(arr,8))