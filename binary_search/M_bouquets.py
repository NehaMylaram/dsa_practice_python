# minimum no.of bouquets to make M bouquets
bloom_days=[7,7,7,7,13,11,12,7]
# brute     TC-O(max-min+1)*N   SC-O(1)
def bouquet(bloom_days,m,k):
    # m= no.of bouquets and k= no.of flowers in one bouquet
    def possible(bloom_days,day,m,k):
        count=0
        bouquets=0
        for i in range(len(bloom_days)):
            if bloom_days[i]<=day:
                count+=1
            else:
                bouquets+=(count//k)
                count=0
        bouquets+=(count//k)
        if bouquets>=m:
            return True
    for i in range(min(bloom_days),max(bloom_days)+1):
        if possible(bloom_days,i,m,k)==True:
            return i
    return -1
#print("minimum days to make bouquets:",bouquet(bloom_days,2,3))
        

# optimal       TC-O(Nlog(max-min+1))  SC-O(1)
def bouquets1(bloom_days,m,k):
    if len(bloom_days)<m*k:
        return -1
    low=min(bloom_days)
    high=max(bloom_days)
    while low<=high:
        mid=(low+high)//2
        def possible(bloom_days,day,m,k):
            count=0
            bouquets=0
            for i in range(len(bloom_days)):
                if bloom_days[i]<=day:
                    count+=1
                else:
                    bouquets+=(count//k)
                    count=0
            bouquets+=(count//k)
            if bouquets>=m:
                return True
        if possible(bloom_days,mid,m,k)==True:
            return mid
            high=mid-1
        else:
            low=mid+1
    return low
print("no.of days:",bouquets1(bloom_days,2,3))
        
