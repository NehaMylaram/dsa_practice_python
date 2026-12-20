'''
Binary Search
1. split into half 
2. search
'''
#coding example
# iterative code of binary search
arr=[3,4,6,7,9,12,16,17]
def binary(arr,n,key):
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif key>arr[mid]:
            low=mid+1
        else:
            high=mid-1
    else:
        return -1
print(binary(arr,len(arr),4))


# recursive code of binary search
def recur_binary(arr,low,high,key):
    if low>high:
        return "not found"
    mid=(low+high)//2
    if key==arr[mid]:
        return mid
    elif key>arr[mid]:
        recur_binary(arr,mid+1,high,key)
    else:
        recur_binary(arr,low,mid-1,key)
arr1=[1,3,5,7,9,10]
print(recur_binary(arr1,0,len(arr)-1,5))


'''
time complexity :
if n=32
n//2=16
n//2=8
n//2=4
n//2=2
n//2=1....
log32=5
therfore, TC-O(nlogn)
'''
'''
mid=low+(high-low) //2
for overflow
'''