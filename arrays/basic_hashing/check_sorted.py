# check whether array s sorted
# brute TC-O(NlogN) SC-O(N)
arr=[1,2,4,6]
def check(arr):
    ans=sorted(arr)
    return arr==ans
print(check(arr))

#optimal    TC-O(N) SC-O(1)
def check1(arr):
    for i in range(len(arr)-1):
        if arr[i]>arr[i+1]:
            return False
    return True
print("optimal:",check1(arr))