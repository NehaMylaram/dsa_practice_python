# find the row with maximum 1s
''' we will be given a 2D matrix where it contains 0s and 1s in sorted order, we have to find row with
max 1s'''
arr=[[0,0,1,1,1],[0,0,0,0,0],[0,1,1,1,1],[0,1,1,1,1]]
# brute
def row_max(arr):
    max_count=-1
    idx=-1
    for i in range(len(arr)):
        count=0
        for j in range(len(arr)):
            count+=arr[i][j]
        if count>max_count:
            max_count=count
            idx=i
    return idx
print(row_max(arr))


# optimal
''' since the rows are sorted we can use binary search to find the first 1 in each row and then
we can find the row with maximum 1s'''
def row_max1(arr):
    # lower bound
    idx=-1
    max_count=-1
    n=len(arr)
    m=len(arr[0])
    for i in range(n):
        low=0
        high=m-1
        ans=m
        while low<=high:
            mid=(low+high)//2
            if arr[i][mid]==0:
                ans=mid
                high=mid-1
            else:
                low=mid+1
        count=m-ans
        if count>max_count:
            max_count=count
            idx=i        
    return idx,max_count
print("optimal:",row_max1(arr))