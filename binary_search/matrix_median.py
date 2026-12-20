# matrix median
nums=[[1,5,7,9,11],
[2,3,4,5,10],
[9,10,12,14,16]]

# brute TC-O(N*MlogN)   SC-O(1)
def matrix_median1(nums):
    array=[]
    for i in range(len(nums)):
        for j in range(len(nums[0])):
            array.append(nums[i][j])
    array.sort()
    print(array)
    return array[len(array)//2]
print(matrix_median1(nums))

# optimal   TC-O(n*logm)    SC-O(1)
from bisect import bisect_right
def matrix_median2(matrix):
    n=len(matrix)
    m=len(matrix[0])
    low=min(row[0] for row in matrix)
    high=max(row[-1] for row in matrix)
    req=(n*m+1)//2
    while low<=high:
        mid=(low+high)//2
        count=0
        for row in matrix:
            count+=bisect_right(row,mid)    # we can use upperbound code instead of this
        if count<req:
            low=mid+1
        else:
            high=mid    # mid might be our answer so we should not elimminate it
    return low
print(matrix_median2(nums))