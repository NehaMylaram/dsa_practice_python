# single element in sorted array
arr=[1,1,2,2,3,3,4,5,5,6,6]
# other elements are in pairs but only one single number to be find
# brute TC-O(n)  SC-O(1)
def single(arr):
    n=len(arr)
    # loop for traversal (linear)
    for i in range(n):
        if i==0: # 1st el has no previous el
            if arr[i]!=arr[i+1]:
                return arr[i]
        elif i==n-1:  # last el has no next el
            if arr[i]!=arr[i-1]:
                return arr[i]
        else:  # check prev and nxt
            if arr[i]!=arr[i-1] and arr[i]!=arr[i+1]:
                return arr[i]
#print(single(arr))
# if we dont put if - elif conditions it throws out of index error


#optimal  TC-O(logn) SC-O(1)
def single1(arr,n):
    # whenever sorted is there we can think of binary search
    if arr[0]!=arr[1]:
        return arr[0]
    if arr[n-1]!=arr[n-2]:
        return arr[n-1]
    low=1
    high=n-2
    while low<=high:
        mid=(low+high)//2
        if arr[mid]!=arr[mid-1] and arr[mid]!=arr[mid+1]:
            return arr[mid]
        if (mid%2==1 and arr[mid]==arr[mid-1]) or (mid%2==0 and arr[mid]==arr[mid+1]):
            low=mid+1
        else:
            high=mid-1
    return -1
arr1=[1,1,2,3,3,4,4]
print(single1(arr1,len(arr1)))
