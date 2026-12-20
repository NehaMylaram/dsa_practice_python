#count subarrays with sum k
def c(arr):
    k=3
    count=0
    for i in range(len(arr)):
        summ=0
        for j in range(i,len(arr)):
            summ+=arr[j]
            if summ==k:
                count+=1
    return count
arr=[1,2,3]
#print(c(arr))


#optimal
def c1(arr,k):
    count=0
    prefix_sum=0
    hashh={0:1}
    for x in arr:
        prefix_sum+=x
        need=prefix_sum-k
        if need in hashh:
            count+=hashh[need]
        hashh[prefx_sum]=hashh.get(prefix_sum,0)+1
    return count
arr=[1,2,3]
#print(c1(arr,3))