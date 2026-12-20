# capacity to ship packages within D days  (least capacity)
weights=[1,2,3,4,5,6,7,8,9,10]
''' we have one ship and have N products with their weights
ship will run once per day, all products should be shipped in given days
so we have to find the least capacity of ship to ship all products'''
# brute TC-O(sum-max*N)=O(N2)  SC-O(1)
# max weight will be our min capacity to start, because unless max element no el will store most of the elements
# and our max capacity will be sum of weights
#  our answer will be between max el and summaton of weights
def capacity(weights,no_of_days):
    def days(weight,capacity):
        day=1
        load=0
        for i in range(len(weights)):
            if load+weights[i]>capacity:
                day=day+1
                load=weight[i]
            else:
                load+=weights[i]
        return day
    for i in range(max(weights),sum(weights)+1):
        days_req=days(weights,i)
        if days_req<=no_of_days:
            return i
    return -1
print(capacity(weights,5))

# optimal      TC-O(log(sum-max+1)*n)     SC-O(1)
def capacity1(weights,no_of_days):
    low=max(weights)
    high=sum(weights)
    while low<=high:
        mid=(low+high)//2
        def days(weight,capacity):
            day=1
            load=0
            for i in range(len(weights)):
                if load+weights[i]>capacity:
                    day=day+1
                    load=weight[i]
                else:
                    load+=weights[i]
            return day
        days_req=days(weights,mid)
        if days_req<=no_of_days:
            high=mid-1
        else:
            low=mid+1
    return low
print("capacity:",capacity(weights,5))