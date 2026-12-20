# brute TC-O(logn)  SC-O(n)
#arr=[3,2,1,5,2]
arr=[10,10,10,10]
def largest(arr):
    arr=sorted(arr)
    print(arr[-1])
#largest(arr)

#better TC-O(N) SC-O(1)
def largest1(arr):
    large=arr[0]
    for i in range(len(arr)):
        if arr[i]>large:
            large=arr[i]
    return large
print("better:",largest1(arr))