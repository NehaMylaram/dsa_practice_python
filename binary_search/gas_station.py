# minimise maximum distance between gas stations
''' we will be given an array which indicates the positions of gas stations placed, we have to place k
new gas stations in that array such that the max distance between gas stations becomes small i.e minimum
'''

arr=[1,7,13]
# brute TC-O(k*n)   SC-O(n)
def gas(arr,k):
    how_many=[0]*(len(arr)-1)   # to mark no.of gas stations placed
    for gas in range(k):
        max_dist=-1
        max_indx=-1
        for i in range(len(arr)-1):
            diff=arr[i+1]-arr[i]
            section_len=diff/(how_many[i]+1)
            if section_len>max_dist:
                max_dist=section_len
                max_indx=i
        how_many[max_indx]+=1
    ans=0
    for i in range(len(arr)-1):
        max_dist=arr[i+1]-arr[i]
        section_len=diff/(how_many[i]+1)
        ans=max(ans,section_len)
    return ans
#print(gas(arr,2))

''' since the brute gives time limit exceeded because of k*n(quadratic) 
therefore we need to optimise the inner loop that is checking max_dist. 
will use priority queue data structure in order to optimise this complexity'''
#better TC-O((n+k)logn) SC-O(n)
# priority queue ds
# we are using min heap
import heapq
def gas1(arr,k):
    n=len(arr)
    how_many=[0]*(n-1)
    pq=[]
    for i in range(n-1):
        heapq.heappush(pq,(-(arr[i+1]-arr[i]),i))
    for gas in range(k):
        dist,idx=heapq.heappop(pq)
        how_many[idx]+=1
        new_dist=(arr[idx+1]-arr[i])/(how_many[idx]+1)
        heapq.heappush(pq,(-new_dist,idx))
    ans=-pq[0][0]
    return ans
#print("better:",gas1(arr,2))

# max heap
def gas2(arr,k):
    n=len(arr)
    how_many=[0]*(n-1)
    pq=[]
    for i in range(n-1):
        heapq.heappush_max(pq,((arr[i+1]-arr[i]),i))
    for gas in range(k):
        dist,idx=heapq.heappop_max(pq)
        how_many[idx]+=1
        new_dist=(arr[idx+1]-arr[i])/(how_many[idx]+1)
        heapq.heappush_max(pq,(new_dist,idx))
    ans=pq[0][0]
    return ans
#print(gas2(arr,2))

# optimal
def gas3(arr,k):
    n=len(arr)
    low=0
    high=max(arr[i+1]-arr[i] for i in range(n-1))
    while high-low>1e-6:
        mid=(low+high)/2
        count=0
        for i in range(n-1):
            diff=arr[i+1]-arr[i]
            count+=int(diff/mid)
            if diff/mid==int(diff/mid):
                count-=1
        if count>k:
            low=mid
        else:
            high=mid
    print("optimal:",high)
gas3(arr,2)