# single number II
# Given an integer array nums where every element appears three times except for one, 
# which appears exactly once, find and return the single element.

nums=[2,2,3,2]
# brute
def num1(nums):
    for i in range(len(nums)):
        count=0
        for j in range(len(nums)):
            if nums[i]==nums[j]:
                count+=1
        if count==1:
            return nums[i]
#print(num1(nums))

# better
def num2(nums):
    freq={}
    for el in nums:
        if el in freq:
            freq[el]+=1
        else:
            freq[el]=1
    for key,value in freq.items():
        if value==1:
            return key
#print(num2(nums))

# optimal
def num3(nums):