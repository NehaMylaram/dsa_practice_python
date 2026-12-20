# kth element of two sorted arrays
''' we wll be given two sorted arrays, in which we have to find kth element 
arr1=[2,3,6,7,9] arr2=[1,4,8,10] after ans=[1,2,3,4,6,7,8,9,10] k=5, el=6
like this we have to find that el in least time complexity. we will be following same pattern of 
median of two sorted arrays'''

arr1=[2,3,6,7,9]
arr2=[1,4,8,10]

# brute TC-O(n+m*logn+m)  SC-O(n+m)
def element(arr1,arr2,k):
    arr1+=arr2
    arr1=sorted(arr1)
    return arr1[k-1]
#print(element(arr1,arr2,5))

# brute   TC-O(n+m)   SC-O(n+m)
# we just removed sorting by sorted() function
def element1(arr1,arr2,k):
    i=0
    j=0
    ans=[]
    while i<len(arr1) and j<len(arr2):
        if arr1[i]<arr2[j]:
            ans.append(arr1[i])
            i+=1
        else:
            ans.append(arr2[j])
            j+=1
    while i<len(arr1):
        ans.append(arr1[i])
        i+=1
    while j<len(arr2):
        ans.append(arr2[j])
        j+=1
    return ans[k-1]
#print("better1:",element1(arr1,arr2,5))


# better2   TC-O(k)   SC-O(1)
#we are not taking all elements into new array instead we track it and print when we got it.
def element2(arr1,arr2,k):
    curr=0
    count=0
    i=0
    j=0
    while i<len(arr1) and j<len(arr2):
        if arr1[i]<arr2[j]:
            curr=arr1[i]
            i+=1
        else:
            curr=arr2[j]
            j+=1
        count+=1
        if count==k:
            return curr
            break
    while i<len(arr1) and count<k:
        curr=arr1[i]
        i+=1
        count+=1
        if count==k:
            return curr
    while j<len(arr2) and count<k:
        curr=arr2[j]
        j+=1
        count+=1
        if count==k:
            return curr
#print("better2:",element2(arr1,arr2,7))
    
# optimal   TC-O(log(min(n,m))) SC-O(1)
# we are taking k elements on left partition and remaining on right. therefore max(l1,l2) is ans
def element3(arr1,arr2,k):
    if len(arr1)>len(arr2):
        arr1,arr2=arr2,arr1
    n1=len(arr1)
    n2=len(arr2)
    low=max(0,k-n2)
    high=min(k,n1)
    while low<=high:
        mid1=(low+high)//2
        mid2=k-mid1
        l1=float('-inf')
        l2=float('-inf')
        r1=float('inf')
        r2=float('inf')
        if mid1>0:
            l1=arr1[mid1-1]
        if mid2>0:
            l2=arr2[mid2-1]
        if mid1<n1:
            r1=arr1[mid1]
        if mid2<n2:
            r2=arr2[mid2]
        if l1>r2:
            high=mid1-1
        elif l2>r1:
            low=mid1=1
        else:
            return max(l1,l2)
print("optimal:",element3(arr1,arr2,7))