# find missing number in the array
nums=[9,6,4,2,3,5,7,0,1]
# brute TC-O(N2)    SCO(1)  Linear search
def missing(nums):
    for i in range(len(nums)+1):
        if i not in nums:
            return i
    return -1
print(missing(nums))

# optimal   TC-O(N) SC-O(1)
def missing1(nums):
    total=0
    for i in range(len(nums)+1): # or total= n*(n+1)//2
        total+=i
    element=total-sum(nums)
    return element
print("optimal:",missing1(nums))

# other approaches
''' 1.sort arr and check acc to indexes takes TC-O(n2) sc-o(n)
2. xor takes o(n)
