# no.of occurences of an element in a sorted array
arr=[2,4,6,8,8,8,11,13]
def count_occur(arr,target):
    def first_occur(arr,target):
        first=-1
        low=0
        high=len(arr)-1
        while low<=high:
            mid=(low+high)//2
            if arr[mid]==target:
                first=mid
                high=mid-1
            elif arr[mid]<target:
                low=mid+1
            else:
                high=mid-1
        return first
    def last_occur(arr,target):
        last=-1
        low=0
        high=len(arr)-1
        while low<=high:
            mid=(low+high)//2
            if arr[mid]==target:
                last=mid
                low=mid+1
            elif arr[mid]<target:
                low=mid+1
            else:
                high=mid-1
        return last
    first=first_occur(arr,target)
    last=last_occur(arr,target)
    return last-first+1
print(count_occur(arr,2))