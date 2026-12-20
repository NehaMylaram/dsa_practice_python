arr=[1,2,3,4,5]
# brute TC-O(N) SC-O(N)
def rotate(arr):
    if not arr:
        return arr
    temp=[]
    for i in range(1,len(arr)):
        temp.append(arr[i])
    temp.append(arr[0])
    return temp
print(rotate(arr))

# optimal    TC-O(N) SC-O(1)
arr1=[]
def rotate1(arr):
    if not arr:
        return arr
    x=arr[0]
    for i in range(len(arr)-1):
        arr[i]=arr[i+1]
    arr[-1]=x
    return arr
print("better:",rotate1(arr1))