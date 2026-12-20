# split array - largest sum
''' we will be given an array and k, we have to split that array into k so that min of maximum sums
is the answer. same like book allocation and painters partition problems.'''
arr=[10,20,30,40]
k=3
def splitted(arr,part,k):
    count=1
    last=arr[0]
    for i in range(1,len(arr)):
        if last+arr[i]<=part:
            last+=arr[i]
        else:
            count+=1
            last=arr[i]
    return count
# brute TC-O(sum-max*n) SC-O(1)
def split(arr,k):
    for i in range(max(arr),sum(arr)+1):
        ans=splitted(arr,i,k)
        if ans<=k:
            return i
    return -1
print("brute:",split(arr,k))

# optimal   TC-O(log(sum-max)*n)    SC-O(1)
def split1(arr,k):
    low=max(arr)
    high=sum(arr)
    while low<=high:
        mid=(low+high)//2
        ans=splitted(arr,mid,k)
        if ans>k:
            low=mid+1
        else:
            high=mid-1
    return low
print("optimal:",split1(arr,k))