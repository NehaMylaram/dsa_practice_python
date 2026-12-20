# painters partition / split array - largest sum

''' painter's partition states that the units of area is to be painted should be divided into k painters 
consecutively, and the max sum is the answer which is min 
[10],[20,30,40] = 10,90-- 90
[10,20],[30,,40] = 30,70 -- 70
[10,20,30],[40] = 60, 40 -- 60
therefore 60 is min(max_sums) is the answer 
we cannot have empty sub arrays
it is also split array and largest sum
'''

#arr=[10,20,30,40]
arr=[5,10,20,30]
# brute TC-O(sum-max*N) SC-O(1)
def painter(arr,k):
    def partition(arr,wall,k):
        count=1
        last=arr[0]
        for i in range(1,len(arr)):
            if arr[i]+last<=wall:
                last+=arr[i]
            else:
                count+=1
                last=arr[i]
        return count
    for i in range(max(arr),sum(arr)+1):
        ans=partition(arr,i,k)
        if ans<=k:
            return i
    return -1
print(painter(arr,3))



# optimal   TC-O(log(sum-max)N))  SC-O(1)
def painters1(arr,k):
    def partition(arr,wall,k):
        count=1
        last=arr[0]
        for i in range(1,len(arr)):
            if arr[i]+last<=wall:
                last+=arr[i]
            else:
                count+=1
                last=arr[i]
        return count
    low=max(arr)
    high=sum(arr)
    while low<=high:
        mid=(low+high)//2
        ans=partition(arr,mid,k)
        if ans>k:
            low=mid+1
        else:
            high=mid-1
    return low
print("optimal:",painters1(arr,3))


''' k=no.of painters
    n=time taken to paint one unit of wall/board
    Time = max sum * n
'''