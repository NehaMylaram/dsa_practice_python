# search element in rotated sorted array with duplicates
# no need to return index, we have to say whether it exits or not
arr=[7,8,1,2,3,3,3,4,5,6]
# brute TC-O(n) SC-O(1)
def search(arr,target):
    for el in arr:
        if el == target:
            return True
    return False
print(search(arr,4))

# optimal TC-O(logn) and at worst O(n) SC-O(1)
def search1(arr,target):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:
            return True
        if arr[low]==arr[mid]==arr[high]:
            low+=1
            high-=1
        # left is sorted
        elif arr[low]<=arr[mid]:
            if arr[low]<=target<arr[mid]:
                high=mid-1
            else:
                low=mid+1
        # right is sorted
        else:
            if arr[mid]<=target<arr[high]:
                low=mid+1
            else:
                high=mid-1
    return False
arr1=[3,3,1,3,3,3,3]
print(search1(arr1,1))