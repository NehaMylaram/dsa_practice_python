#brute force
arr=[5,3,2,4,1]
def count_inversions(arr):
    count=0
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]>arr[j]:
                count+=1
    return count
print(count_inversions(arr))

#