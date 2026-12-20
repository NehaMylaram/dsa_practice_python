# maximum consecutive ones
''' we have to find the maximum number of consecutive 1's in an array of 0's and 1's.'''
# brute TC-O(N^2) SC-O(1)
arr=[1,1,0,1,1,1]
def max_consecutive_ones(arr):
    max_count=0
    for i in range(len(arr)):
        count=0
        if arr[i]==1:
            for j in range(i,len(arr)):
                if arr[j]==1:
                    count+=1
                else:
                    break
            max_count=max(max_count,count)
    return max_count
print(max_consecutive_ones(arr))

# optimal   TC-O(N) SC-O(1)
def max_consecutive_ones_optimal2(arr):
    max_count=0
    count=0
    for i in range(len(arr)):
        if arr[i]==1:
            count+=1
            max_count=max(max_count,count)
        else:
            count=0
    return max_count
print(max_consecutive_ones_optimal2(arr))