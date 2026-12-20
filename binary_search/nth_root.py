# find Nth root of number
# brute  TC-O(mxlogn)  SC-O(1)
def root(m,n):
    for i in range(1,m+1):
        val=i**n
        if val==m:
            return i
        elif val>m:
            break
    return -1
print(root(27,3))

# optimal       TC-O(log MxN) SC-O(1)
def root1(M,N):
    low=1
    high=M
    while low<=high:
        mid=(low+high)//2
        val=mid**N
        if val==M:
            return mid
        elif val>M:
            high=mid-1
        else:
            low=mid+1
    return -1
#print("Nth root:",root1(10,1))