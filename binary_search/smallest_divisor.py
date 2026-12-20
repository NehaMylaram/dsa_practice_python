# find smallest divisor for given threshold
# here an array is given and a threshold too, we have to find smallest divvisor
# that divides els of array and their sums < threshold
arr=[7,11,16,20]
# brute  TC-O(max*n)  SC-O(1)
import math
def smallest_divisor(arr,threshold):
    for i in range(1,max(arr)+1):
        total=0
        for el in arr:
            total+=math.ceil(el/i)
        if total<=threshold:
            return i
    return -1
#print(smallest_divisor(arr,12))


# optimal   TC-O(log(max)N)  SC-O(1)
def smallest(arr,threshold):
    low=1
    high=max(arr)
    while low<=high:
        mid=(low+high)//2
        total=0
        for el in arr:
            total+=(el+mid-1)//mid
            # ceiling division : [a/b]=(a+b-1)/b
            if total>threshold:
                break
        if total<=threshold:
            high=mid-1
        else:
            low=mid+1
    return low
arr1=[7,11,16,20]
print(smallest(arr1,12))