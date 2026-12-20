# floor : largest no. in arr <= x
# ceil : smallest no. in arr >= x

#floor
arr=[10,20,30,40,50]
def floor(arr,target,n):
    ans=-1
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        #may be an answer (or) cannit be an answer!
        if arr[mid]<=target:
            ans=mid
            low=mid+1
        else:
            high=mid-1
    return arr[ans]
print(floor(arr,25,len(arr)))

#ceil
def ceil(arr,target,n):
    ans=-1
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        #may be an answer (or) cannit be an answer!
        if arr[mid]>=target:
            ans=mid
            high=mid-1
        else:
            low=mid+1
    return arr[ans]
print(ceil(arr,25,len(arr)))