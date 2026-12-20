
'''
        1
    1       1
 1      2       1
'''
#3 types of questions will be asked :
#1. row,col=x,y find el 
#2. print nth row
#3. print pascal's triangle

# question no. 1 [we have to cal ncr to get el] r-1Cc-1(ncr)
# we just take n to n-r ! and r! then we do factn//factr
def row_col(row,col):
    n=row
    r=col
    factn=1
    factr=1
    for i in range(n,n-r,-1):
        factn*=i
    for j in range(1,r+1):
        factr*=j
    res=factn//factr
    return res
#print(row_col(5,3))


# question no. 2   TC-O(n) SC-O(1)
def row_col1(n):
    ans=1
    #ans*(row-col)//col
    print(ans)
    for col in range(1,n):
        ans=ans*(n-col)
        ans=ans//col
        print(ans)
#row_col1(5)


# question no.3  have to return lost of every row's list
def row_col2(n):
    ans=[]
    for row in range(1,n+1):
        res=1
        temp=[]
        temp.append(1)
        for col in range(1,row):
            res=res*(row-col)
            res=res//col
            temp.append(res)
        ans.append(temp)
    return ans
print(row_col2(10))