# we have to find kth missing number in increasing array
arr=[2,3,4,7,11]
''' here 1,2,3,4,5,6,7,8,9,10,11 numbers we can know the positions of numbers
and we can know the missing numbers positons too
here 5th number which is missing is 9 so we have to return 9'''
# brute  TC-O(M*N)  SC-O(M)
def missing(arr,k):
    n=[]
    for i in range(1,max(arr)+1):
        if i not in arr:
            n.append(i)
    return n[k-1]
print(missing(arr,5))

#strivers brute TC-O(n)  SC-O(1)
def missing1(arr,k):
    for i in range(len(arr)+1):
        if arr[i]<=k:
            k+=1
        else:
            break
    return k
print("missing number:",missing1(arr,5))


# optimal
def missing2(arr,k):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        missing=arr[mid]-(mid+1)
        if missing<k:
            low=mid+1
        else:
            high=mid-1
        #ans=k-missing i.e ans=high+1+k
        #ans=low+k
    return low+k
print("optimal :",missing2(arr,5))

''' since ans=arr[high]+more
    more=k-missing
    missing=arr[high]-(high-1)  i.e arr[mid]-(mid-1)
    therefore, 
    ans=arr[high]+k-(arr[high]-(high-1))
    ans= arr[high]+k-arr[high]+high+1
        = k+high+1
        since high=low+1
        ans= low+k
this is the logic behind return low+k
we have to explain this'''