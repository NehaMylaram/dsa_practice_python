# search element in rotated sorted array no duplicates
arr=[7,8,9,1,2,3,4,5,6]
#brute TC-O(n)  SC-O(1)
def search(arr,target):
    for i in range(len(arr)):
        if arr[i]==target:
            return i
    return -1
print(search(arr,2))

# in statement we notice search and sorted hence it can be solved by using binary search
#optimal TC-O(logn) SC-O(1)
def search1(arr,target):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:
            return mid
        # left half is sorted
        if arr[low]<=arr[mid]:
            if arr[low]<=target<arr[mid]:
                high=mid-1
            else:
                low=mid+1
        # right half is sorted
        else:
            if arr[mid]<=target<arr[high]:
                low=mid+1
            else:
                high=mid-1
    return -1
print(search1(arr,1))