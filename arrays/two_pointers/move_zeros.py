nums=[0,1,0,3,12]
# brute TC-O(N) SC-O(N)
def move_zeros(nums):
    temp=[]
    for el in nums:
        if el!=0:
            temp.append(el)
    zeros=len(nums)-len(temp)
    for i in range(zeros):
        temp.append(0)
    return temp
print("brute:",move_zeros(nums))

# optimal   TC-O(N) SC-O(1)
def move_zeros1(nums):
    i=0
    j=0
    while j<len(nums):
        if nums[j]!=0:
            nums[i],nums[j]=nums[j],nums[i]
            i+=1
        j+=1
    return nums
print(move_zeros1(nums))