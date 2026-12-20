n=5
for i in range(n):
    for j in range(i+1):
        print("*",end=' ')
    print()
'''
*
* *
* * *
* * * * 
* * * * *
'''

for i in range(n+1):
    for j in range(1,i+1):
        print(j,end=' ')
    print()
''' 
1
1 2 
1 2 3 
1 2 3 4
1 2 3 4 5
'''

for i in range(n+1):
    for j in range(1,i+1):
        print(i,end=' ')
    print()

'''
1
2 2 
3 3 3 
4 4 4 4 
5 5 5 5 5 '''


for i in range(n):
    for j in range(i+1):
        print(chr(65+j),end=" ")
    print()

'''
A 
A B 
A B C 
A B C D 
A B C D E
'''
for i in range(n):
    for j in range(i+1):
        print(chr(65+i),end=" ")
    print()
'''
A 
B B 
C C C 
D D D D 
E E E E E 
'''


n=5
for i in range(n):
    for j in range(i+1):
        print((i+j+1)%2,end=" ")
    print()
'''
1
0 1
1 0 1
0 1 0 1
1 0 1 0 1
'''


n=5
num=1
for i in range(1,n+1):
    for j in range(i):
        print(num,end=" ")
        num+=1
    print()

'''
1 
2 3 
4 5 6 
7 8 9 10 
11 12 13 14 15 
'''