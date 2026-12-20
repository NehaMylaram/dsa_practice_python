n=5 
for i in range(1,n+1):
    for j in range(n-i+1):
        print("*",end=" ")
    print()
'''
* * * * *
* * * *
* * *
* *
*
'''

for i in range(n):
    for j in range(1,n-i+1):
        print(j,end=" ")
    print()
'''
1 2 3 4 5
1 2 3 4
1 2 3
1 2 
1
'''


for i in range(n-1,-1,-1):
    for j in range(i+1):
        print(chr(65+j),end=" ")
    print()
'''
A B C D E 
A B C D 
A B C 
A B 
A
'''
