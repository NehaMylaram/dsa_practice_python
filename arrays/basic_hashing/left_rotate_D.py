arr=[1,2,3,4,5]

# brute TC-O(N) SC-O(N)
def rotate_D(arr,k):
    if not arr:
        return arr
    temp=[]
    k=k%len(arr)
    for i in range(k,len(arr)):
        temp.append(arr[i])
    for i in range(k):
        temp.append(arr[i])
    return temp
print("brute:",rotate_D(arr,3))

# optimal
arr1=[1,2,3,4,5]
def rotate_d1(arr,k):
    n=len(arr)
    if not arr:
        return arr
    def reverse(arr,left,right):
        while left<right:
            arr[left],arr[right]=arr[right],arr[left]
            left+=1
            right-=1
    reverse(arr,0,k-1)
    reverse(arr,k,n-1)
    reverse(arr,0,n-1)
    return arr
print("optimal:",rotate_d1(arr1,3))