n=4
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()


'''
  * * * *
  * * * *
  * * * *
  * * * *
'''

# nums
for i in range(n):
    for j in range(n):
        print(j,end=" ")
    print()
'''
1 2 3 4 
1 2 3 4 
1 2 3 4 
1 2 3 4 
'''

#char 
for i in range(n):
    for j in range(i+1):
        print(chr(65+j),end=" ")
    print()
'''
A B C D
A B C D
A B C D
A B C D
'''