# find median of two sorted arrays
''' we will be given two arrays which are sorted, we have to find the median of that two sorted arrays
ex : arr1=[2,4,6] and arr2=[1,3,5] median is arr=[1,2,3,4,5,6] median=3.5
if n is even two numbers have to be take if n is odd middle is the median'''

# brute  TC-O(n+m)*O(logn)  SC-O(n+m)
arr1=[2,4,6]
arr2=[1,3,5]
def median(arr1,arr2):
    arr1+=arr2
    arr1=sorted(arr1)
    n=len(arr1)
    if n%2==0:
        el1=arr1[n//2]
        el2=arr1[(n-1)//2]
        return (el1+el2)/2
    else:
        return arr1[n//2]
#print("median:",median(arr1,arr2))

# better 1  TC-O(n+m)   SC-O(n+m)
def median1(arr1,arr2):
    ans=[]
    i=0
    j=0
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
    n=len(ans)
    print(ans)
    if n%2==0:
        el1=ans[n//2]
        el2=ans[(n-1)//2]
        return (el1+el2)/2
    else:
        return ans[n//2]
#print("median1:",median1(arr1,arr2))

#better2    TC-O(n+m)   SC-O(1)
def median2(arr1,arr2):
    prev=0
    curr=0
    count=0
    n=len(arr1)+len(arr2)
    i=0
    j=0
    while i<len(arr1) and j<len(arr2):
        prev=curr
        if arr1[i]<arr2[j]:
            curr=arr1[i]
            i+=1
        else:
            curr=arr2[j]
            j+=1
        count+=1
        if count==n//2+1:
            break
    while i<len(arr1) and count<n//2+1:
        prev=curr
        curr=arr1[i]
        i+=1
        count+=1
    while j<len(arr2) and count<n//2+1:
        prev=curr
        cuur=arr2[j]
        j+=1
        count+=1
    print(prev,curr)
    if n%2==0:
        return (prev+curr)/2
    else:
        return curr
    return -1
#print(median2(arr1,arr2))


# optimal 
def median3(arr1,arr2):
    n1=len(arr1)
    n2=len(arr2)
    low=0
    high=n1
    left=(n1+n2+1)//2
    while low<=high:
        mid1=(low+high)//2
        mid2=left-mid1
        l1=float('-inf') if mid1==0 else arr1[mid1-1]
        l2=float('-inf') if mid1==0 else arr2[mid2-1]
        r1=float('inf') if mid1==n1 else arr1[mid1]
        r2=float('inf') if mid2==n2 else arr2[mid2]
        if l1>r2:
            high=mid1-1
        elif l2>r1:
            low=mid1+1
        else:
            el1=max(l1,l2)
            el2=min(r1,r2)
        if (n1+n2)%2==0:
            ans=(el1+el2)/2
            return ans
        else:
            return el1
print(median3(arr1,arr2))