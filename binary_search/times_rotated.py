# find how many times array is rotated 
# for distinct
# simple sol TC-O(logn) SC-O(1)
arr=[3,4,5,6,1,2]
# brute TC-O(n)
def time(arr):
    low=0
    high=len(arr)-1
    ans=float('inf')
    idx=-1
    while low<high:
        mid=(low+high)//2
        if arr[low]<=arr[high]:
            ans=min(ans,arr[low])
            idx=low
            break
        elif arr[low]<=arr[mid]:
            ans=min(arr[low],ans)
            idx=low
            low=mid+1
        else:
            ans=min(arr[mid],ans)
            idx=mid
            high=mid-1
    return idx
print(time(arr))

# for duplicates
'''arr1=[4,4,5,6,7,8,0,1,1,2,2]
def times(arr):
    low=0
    high=len(arr)-1
    ans=float('inf')
    idx=-1
    while low<=high:
        mid=(low+high)//2
        # remove duplicates
        if arr[low]==arr[mid]==arr[high]:
            ans=min(arr[low],ans)
            low+=1
            high-=1
           # idx=low
        # left half sorted
        elif arr[low]<=arr[mid]:
            ans=min(ans,arr[low])
            low=mid+1
            idx=low
        # right half sorted
        else:
            ans=min(ans,arr[mid])
            high=mid-1
            idx=mid
    return idx
print(times(arr1))'''
