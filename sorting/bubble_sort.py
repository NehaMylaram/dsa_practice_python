# bubble sort
# n*(n+1)//2  TC-O(n2) worst/avg and best case is TC-O(n)
# push max to last
arr=[54,3,2,1]
def bubble(arr):
    n=len(arr)
    for i in range(n-1,0,-1):
        didswap=False
        for j in range(i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                didswap=True
        if not didswap:
            break
        #print("runs")
    return arr
print(bubble(arr))