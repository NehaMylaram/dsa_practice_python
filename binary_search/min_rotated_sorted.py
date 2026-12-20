# find minimum in rotated sorted array
arr=[4,5,6,0,1,2]
# brute -- linear search  TC-O(n)  SC-O(1)
def mini(arr):
    x=arr[0]
    for i in range(len(arr)):
        if arr[i]<x:
            x=arr[i]
    return x
print(mini(arr))

# optimal --binary search  TC-O(logn)  SC-O(1)
def mini1(arr):
    low=0
    high=len(arr)-1
    while low<high:
        mid=(low+high)//2
        if arr[mid]>arr[high]:
            low=mid+1
        else:
            high=mid
    return arr[low]
print(mini1(arr))

# type 2 
def mini2(arr,n):
    low=0
    high=n-1
    ans=float('inf')
    while low<high:
        mid=(low+high)//2
        if arr[low]<=arr[high]:
            ans=min(ans,arr[low])
            break
        # left sorted
        elif arr[low]<=arr[mid]:
            ans=min(ans,arr[low])
            low=mid+1
        # right sorted
        else:
            ans=min(ans,arr[mid])
            high=mid-1
    return ans
print(mini2(arr,len(arr)))

# if array contains duplicates
def mini3(arr):
    low=0
    high=len(arr)-1
    ans=float('inf')
    while low<=high:
        mid=(low+high)//2
        # remove duplicates
        if arr[low]==arr[mid]==arr[high]:
            ans=min(arr[low],ans)
            low+=1
            high-=1
        # left half sorted
        elif arr[low]<=arr[mid]:
            ans=min(ans,arr[low])
            low=mid+1
        # right half sorted
        else:
            ans=min(ans,arr[mid])
            high=mid-1
    return ans
arr1=[4,4,5,6,0,1,1,2,2]
print(mini3(arr1))