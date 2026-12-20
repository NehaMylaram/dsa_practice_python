#brute  TC-O(NlogN) SC-O(1)
#arr=[12,35,1,10,34,1]
arr=[10,10,9,8]
def sec(arr):
    arr=sorted(arr)
    largest=arr[-1]
    for i in range(len(arr)-1,-1,-1):
        if arr[i]!=largest:
            return arr[i]
            break
print(sec(arr))

# optimal TC-O(N)   SC-O(1)
def sec1(arr):
    large=None
    sec_large=None
    for i in range(len(arr)):
        if large is None or arr[i]>large:
            sec_large=large
            large=arr[i]
        elif arr[i]!=large:
            if sec_large is None or arr[i]>sec_large:
                sec_large=arr[i]
    return sec_large
print("better:",sec1(arr))