#search insert position
''' ex: arr=[1,2,4,7] let's insert x=6 in arr, we have to find lower bound (arr[idx]>=x) 
so we can insert it at its pos.'''
arr=[1,2,4,7]
def insert(arr,val,n):
    ans=n
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        # may be an answer (or) cannot be an answer!
        if arr[mid]>=val:
            ans=mid
            high=mid-1
        else:
            low=mid+1
    return ans
print(insert(arr,6,len(arr)))