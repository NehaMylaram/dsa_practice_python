# find peak element 2
''' we are having a 2D matrix of low to peak and to low elements. the peak el cannot be peak if its four 
directions els are not < that. a matrix can have any no.of peak els. return index'''
matrix=[[4,2,5,1,4,5],
[2,9,3,2,3,2],
[1,7,6,0,1,3],
[3,6,2,3,7,2]]
# brute TC-O(n*m*n)   SC-O(1)
def peak_el(matrix):
    rows=len(matrix)
    cols=len(matrix[0])
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            up=matrix[i-1][j] if i> 0 else -1
            down=matrix[i+1][j] if i<rows-1 else -1
            left=matrix[i][j-1] if j>0 else -1
            right=matrix[i][j+1] if j<cols-1 else -1
            if matrix[i][j]>up and matrix[i][j]>down and matrix[i][j]>left and matrix[i][j]>right:
                return (i,j)
print(peak_el(matrix))

# better    TC-O(n*m)   SC-O(1)
def peak_el2(matrix):
    rows=len(matrix)
    cols=len(matrix[0])
    for i in range(rows):
        max_idx=0
        for j in range(cols):
            if matrix[i]>matrix[i+1]:
                max_inx=j
        up=matrix[i-1][j] if i>0 else -1
        down=matrix[i+1][j] if i<rows-1 else -1
        if matrix[i][max_idx]>up and matrix[i][max_idx]>down:
            return [i,max_idx]
print("better:",peak_el2(matrix))

# optimal
def peak_el3(matrix):
    