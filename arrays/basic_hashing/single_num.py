# number that appears once
# brute TC-O(N2)    SC-O(1)
def single_num(nums):
    for i in range(len(nums)):
        count=0
        for j in range(len(nums)):
            if nums[i]==nums[j]:
                count+=1
        if count==1:
            return nums[i]
            break

# Better    TC-O(NlogN)  SC-O(1)
def single_nums1(nums):
    nums.sort()
    for i in range(0,len(nums)-1,2):
        if nums[i]!=nums[i+1]:
            return nums[i]
    return nums[-1]


# better 2  TC-O(N)  SC-O(N)
nums = [4, 1, 2, 1, 2]

freq = {}

for num in nums:
    freq[num] = freq.get(num, 0) + 1

for num in freq:
    if freq[num] == 1:
        print(num)
        break



# optimal   TC-O(N)  SC-O(1)
def single_num2(nums):
    xor=0
    for num in nums:
        xor^=num
    return xor