#search in 2D matrix
''' we will be given a 2D matrix which is sorted, we have to find target el, in leetcode we have to 
return true if it exists else false. in GFG we have to return its indexes'''
matrix=[[1,3,5,7],
[10,11,16,20],
[23,30,34,50]]
target=34
# brute TC-O(n*m)   SC-O(1)
def matrix_search0(matrix,target):
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j]==target:
                return True
    return False
print(matrix_search0(matrix,target))

#better (staircase search) in leetcode and optimal in GFG
# TC-O(n+m)   SC-O(1)
def matrix_search1(matrix,target):
    n=len(matrix)
    m=len(matrix[0])
    i=0
    j=m-1
    while i<n and j>=0:
        if matrix[i][j]==target:
            return True
        elif matrix[i][j]>target:
            j-=1
        else:
            i+=1
    return False
print("better:",matrix_search1(matrix,target))

# optimal   TC-O(nLogm)     SC-O(1)
def matrix_search2(matrix,target):
    for i in range(len(matrix)):
        n=len(matrix)
        m=len(matrix[0])
        low=0
        high=m-1
        while low<=high:
            mid=(low+high)//2
            if matrix[i][mid]==target:
                return True
            elif matrix[i][mid]<target:
                low=mid+1
            else:
                high=mid-1
    return False
print("optimal:",matrix_search2(matrix,target))

# striver optimal   TC-O(log(n*m))  SC-O(1)
def matrix_search2(matrix,target):
    n=len(matrix)
    m=len(matrix[0])
    low=0
    high=(n*m)-1
    while low<=high:
        mid=(low+high)//2
        i=mid//m
        j=mid%m
        if matrix[i][j]==target:
            return True
        elif matrix[i][j]<target:
            low=mid+1
        else:
            high=mid-1
    return False
print("optimal2:",matrix_search2(matrix,target))