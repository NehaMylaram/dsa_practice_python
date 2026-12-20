# finding square root of a number 
# brute TC-O(n)  SC-O(1)
def sqrt(n):
    ans=0
    for i in range(n):
        if i*i<=n:
            ans=i
        else:
            break
    return ans
#print(sqrt(28))

# optimal   TC-O(logn)  SC-O(1)
# if a qsn contains to find min or max el or to find b/w 1-n always binary search
def sqrt1(n):
    low=0
    high=n
    while low<=high:
        mid=(low+high)//2
        if mid**2>=n:   # check box
            high=mid-1
        else:
            low=mid+1
    return high
print("sqrt:",sqrt1(48))