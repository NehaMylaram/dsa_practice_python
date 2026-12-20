# remove duplicates from sorted array
# brute     TC-O(N2)    SC-O(N)
#arr=[1,1,1]
arr=[1,1,2,2,3,3]
def dup(arr):
    temp=[]
    for i in range(len(arr)):
        if arr[i] not in temp:
            temp.append(arr[i])
    return temp
print(dup(arr))

#better     TC-O(N) SC-O(N)
#there we were checking every el, now will check a[i]!=a[i-1]
def dup1(arr):
    temp=[arr[0]]
    for i in range(1,len(arr)):
        if arr[i]!=arr[i-1]:
            temp.append(arr[i])
    return temp
print("better:",dup1(arr))

# optimal
def dup2(arr):
    i=0
    for j in range(len(arr)):
        if arr[i]!=arr[j]:
            arr[i+1]=arr[j]
            i+=1
    return arr[:i+1]
print("optimal:",dup2(arr))