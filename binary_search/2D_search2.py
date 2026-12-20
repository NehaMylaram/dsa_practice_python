# search 2D matrix - 2
''' we have a matrix where indvidual rows and columns are sorted in ascending order.
We have to search for a target element in the matrix.'''
matrix=[[1,4,7,11,15],
[2,5,8,12,19],
[3,6,9,16,22],
[10,13,14,17,24],
[18,21,23,26,30]]
target=14

# brute TC-O(n*m)   SC-O(1)
def matrix_search1(matrix,target):
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j]==target:
                return (i,j)
    return (-1,-1)
print(matrix_search1(matrix,target))

# Better    TC-O(nlogm) SC-O(1)
def matrix_search2(matrix,target):
    for i in range(len(matrix)):
        n=len(matrix)
        m=len(matrix[0])
        low=0
        high=m-1
        while low<=high:
            mid=(low+high)//2
            if matrix[i][mid]==target:
                return (i,mid)
            elif matrix[i][mid]<target:
                low=mid+1
            else:
                high=mid-1
    return (-1,-1)
print("better:",matrix_search2(matrix,target))


# optimal   TC-O(n+m)   SC-O(1)
''' binary search still exists here as elimination, not straight over'''
def matrix_search3(matrix,target):
    n=len(matrix)
    m=len(matrix[0])
    row=0
    col=m-1
    while row<n and col>=0:
        if matrix[row][col]==target:
            return (row,col)
        elif matrix[row][col]>target:
            col-=1
        else:
            row+=1
    return (-1,-1)
print("optimal:",matrix_search3(matrix,target))