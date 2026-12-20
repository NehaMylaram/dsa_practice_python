# book allocation
arr=[25,46,28,49,24]
''' we are give an arra that represents no.of pages in each book, we have to allocate books to the 
given S students so that each student can get atleast one book or more. we have to find min of
maximum pages allocated to students
we take max to sum(arr) as our range
    25  47  28  49  24
    s1  s2  s3  - s4 -  == 49+24=73
    s1  s2  -s3-    s4 == 77
    -s1- s2   s3    s4 == 71
min(max)=71'''

# brute
def books(arr,students):
    if len(arr)<students:
        return -1
    def stud(arr,pages):
        no_of_stud=1
        pages_alloc=0
        for i in range(len(arr)):
            if (pages_alloc+arr[i])<=pages:
                pages_alloc+=arr[i]
            else:
                no_of_stud+=1
                pages_alloc=arr[i]
        return no_of_stud
    for i in range(max(arr),sum(arr)):
        ans=stud(arr,i)
        if ans==students:
            return i
print(books(arr,4))


# optimal       TC-O(log(sum-max)*N)    SC-O(1)
def book1(arr,students):
    def stud(arr,pages):
        no_of_stud=1
        pages_alloc=0
        for i in range(len(arr)):
            if (pages_alloc+arr[i])<=pages:
                pages_alloc+=arr[i]
            else:
                no_of_stud+=1
                pages_alloc=arr[i]
        return no_of_stud
    low=max(arr)
    high=sum(arr)
    while low<=high:
        mid=(low+high)//2
        ans=stud(arr,mid)
        if ans>students:
            low=mid+1
        else:
            high=mid-1
    return low
print(book1(arr,4))