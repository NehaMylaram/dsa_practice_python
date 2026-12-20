#lower bound : smallest index such that arr[index]>=target
arr=[1,2,3,3,5,8,8,10,10,11]
def bound(arr,target,n):
    ans=n
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        #may be an answer (or) cannot be an answer!
        if arr[mid]>=target:
            ans=mid
            high=mid-1
        else:
            low=mid+1
    return ans
print(bound(arr,2,len(arr)))

#upper bound: smallest index such that arr[index]>target
def upper_bound(arr,target,n):
    ans=n
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]>target:
            ans=mid
            high=mid-1
        else:
            low=mid+1
    return ans
print(upper_bound(arr,3,len(arr)))