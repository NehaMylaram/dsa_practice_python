# aggressive cows
arr=[0,3,4,7,9,10]
''' we have given stalls, and no.of cows too. we have to place cows at stalls such that the distance
between two cows is min and the ans will be max of min distances. we we have atleast two cows'''
''' for min distance :
 1 - 0  3   4   7   9   10 ===
    c1  c2  c3  c4
 2- c1  c2      c3  c4
 3- c1  c2      c3      c4
 4- c1      c2      c3  x
therefore 5 is also not possible
min is always 1 because the first cow is always placed at first pos
max is (max-min)'''

# brute (linear)    TC-O((max-min)*N) i.e O(n2)  SC-O(1)
def aggressive(arr,cows):
    arr=sorted(arr)
    def can_we_place(arr,dist,cows):
        count=1
        last_cow=arr[0]
        for i in range(1,len(arr)):
            if arr[i]-last_cow>=dist:
                count+=1
                last_cow=arr[i]
        return count
    for i in range(1,(max(arr)-min(arr))):
        ans=can_we_place(arr,i,cows)
        if ans==cows:
            return i
print(aggressive(arr,4))


#optimal    TC-O(NlogN) i.e O(logmax-min)*O(logN)    SC-O(1)
def aggressive1(arr,cows):
    arr=sorted(arr)     # O(N)
    def can_we_place(arr,dist,cows):
        count=1
        last_cow=arr[0]
        for i in range(1,len(arr)):
            if arr[i]-last_cow>=dist:
                count+=1
                last_cow=arr[i]
        if count>=cows:
            return True
        else:
            return False
    low=1
    high=arr[-1]-arr[0]
    while low<=high:
        mid=(low+high)//2
        if can_we_place(arr,mid,cows)==True :
            low=mid+1
        else:
            high=mid-1
    return high
print("optimal:",aggressive(arr,4))


'''if count>=cows:
            return True
        else:
            return False



if can_we_place(arr,i,cows)==True:
            continue
        else:
            return i-1'''