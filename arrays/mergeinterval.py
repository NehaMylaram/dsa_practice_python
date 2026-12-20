arr=[[1,3],[2,6],[8,10],[9,11],[4,5]]
#brute      TC-O(n2)  SC-O(n)
def merge(arr):
    ans=[]
    arr.sort()
    for i in range(len(arr)):
        start=arr[i][0]
        end=arr[i][1]
        if ans and end<=ans[-1][1]:
            continue
        for j in range(i+1,len(arr)):
            if arr[j][0]<=end:
                end=max(end,arr[j][1])
            else:
                break
        ans.append([start,end])
    return ans
#print(merge(arr))

#better/optimal     TC-O(nlogn)     SC-O(n)
#we maintan a current merged interval then travel. after completeing shift another current interval
def merge1(arr):
    ans=[]
    arr.sort()
    for start,end in arr:
        if not ans or start>ans[-1][1]:
            ans.append([start,end])
        else:
            ans[-1][1]=max(ans[-1][1],end)
    return ans
print(merge1(arr))