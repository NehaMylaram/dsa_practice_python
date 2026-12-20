# runs for n+n-1+n-2.....+2+1  therefore,  TC-O(n2)
# always select minimum and swap with its position
# non-decreasing
arr=[13,46,24,52,20,9]
def select(arr):
    for i in range(len(arr)-1):
        mini=i
        for j in range(i+1,len(arr)):
            if arr[j]<arr[mini]:
                mini=j
        arr[i],arr[mini]=arr[mini],arr[i]
    return arr
#print(select(arr))


# for max (non-increasing order)
def select1(arr):
    for i in range(len(arr)-1):
        maxi=i
        for j in range(i+1,len(arr)):
            if arr[j]>arr[maxi]:
                maxi=j
        arr[i],arr[maxi]=arr[maxi],arr[i]
    return arr
print(select1(arr))