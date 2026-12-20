# set matrix zeroes
#brute   TC-O(nm(n+m))  SC-O(1)
matrix=[[1,1,1],[1,0,1],[1,1,1]]
def Set_matrix(matrix):
    n=len(matrix)     # no.of rows
    m=len(matrix[0])  # no.of cols
    for i in range(n):
        for j in range(m):
            if matrix[i][j]==0:
                for k in range(m):   # set row 
                    if matrix[i][k]!=0:
                        matrix[i][k]=-1
                for k in range(n):   # set col
                    if matrix[k][j]!=0:
                        matrix[k][j]=-1
    for i in range(n):
        for j in range(m):
            if matrix[i][j]==-1:
                matrix[i][j]=0
    return matrix

#print(Set_matrix(matrix))


#better   TC-O(nm)  SC-O(m+n)
def Set_matrix1(matrix):
    row=[0]*len(matrix)
    col=[0]*len(matrix[0])
    for i in range(len(row)):
        for j in range(len(col)):
            if matrix[i][j]==0:
                row[i]=1
                col[j]=1
    for i in range(len(row)):
        for j in range(len(col)):
            if row[i]==1 or col[j]==1:
                matrix[i][j]=0
    return matrix
#print(Set_matrix1(matrix))


#optimal  
def Set_matrix2(matrix):           #maharastra band
    n=len(matrix)
    m=len(matrix[0])
    col0=1
    for i in range(n):
        for j in range(1,m):
            if matrix[i][j]==0:
                matrix[i][0]=0
                matrix[0][j]=0
        if matrix[i][0]==0:
            col0=0
    for i in range(1,n):
        for j in range(1,m):
            if matrix[i][0]==0 or matrix[0][j]==0:
                matrix[i][j]=0
    if matrix[0][0]==0:
        for j in range(m):
            matrix[0][j]=0
    if col0==0:
        for i in range(n):
            matrix[i][0]=0
    return matrix
print(Set_matrix2(matrix))