# we have to find the peak element n the given array
''' The element should be greater than its neighbours.
    arr[i-1]<arr[i]>arr[i+1]'''
arr1=[1,2,3,4,5,6,7,8,5,1]
arr2=[10,2,3,4,5]
arr3=[5]
arr4=[5,4,3,2,3,4,5]
arr5=[1,2]
arr6=[1,5,1,2,1]
# brute     TC-O(N) SC-O(1)
def peak(arr):
    n=len(arr)
    for i in range(len(arr)):
        if (i==0 or arr[i-1]<arr[i]) and (i==n-1 or arr[i+1]<arr[i]):
            return i
'''(if im 1st el no need to check left el else check left el) and (if im last el no need to check
right el else check right el)'''
#print(peak(arr1))

# optimal       TC-O(logn)  SC-O(1)
''' /\/\/\ peak el.. i.e increse-decrease or decrease - increase graph like structure
will have peak always on top. if [1,5,1,2,1] in this case will fall in lower part we dont find peak 
hence our code works for it efficiently for two peaks array also'''
def peak1(arr):
    n=len(arr)
    if n==1:
        return 0
    if arr[0]>arr[1]:
        return 0
    if arr[n-1]>arr[n-2]:
        return n-1
    low=1
    high=n-2
    while low<=high:
        mid=(low+high)//2
        if arr[mid]>arr[mid-1] and arr[mid]>arr[mid+1]:
            return mid
        elif arr[mid]>arr[mid-1]:
            low=mid+1
        else:
            high=mid-1
    return -1
print("optimal1:",peak1(arr1))
print("optimal2:",peak1(arr2))
print("optimal3:",peak1(arr3))
print("optimal4:",peak1(arr4))
print("optimal5:",peak1(arr5))
print("optimal6:",peak1(arr6)) 