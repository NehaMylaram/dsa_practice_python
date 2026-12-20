# union of two sorted arrays
arr1=[1,2,2,3,4]
arr2=[2,3,5,6]
# brute
def uni(arr1,arr2):
    union=[]
    for el in arr1:
        if el not in union:
            union.append(el)
    for el in arr2:
        if el not in union:
            union.append(el)
    return union
#print(uni(arr1,arr2))

#optimal
def uni1(arr1,arr2):
    union=[]
    i=0
    j=0
    while i<len(arr1) and j<len(arr2):
        if arr1[i]<arr2[j]:
            if not union or union[-1]!=arr1[i]:
                union.append(arr1[i])
            i+=1
        elif arr1[i]>arr2[j]:
            if not union or union[-1]!=arr2[j]:
                union.append(arr2[j])
            j+=1
        else:
            if not union or union[-1]!=arr1[i]:
                union.append(arr1[i])
            i+=1
            j+=1
    while i<len(arr1):
        if not union or union[-1]!=arr1[i]:
            union.append(arr1[i])
        i+=1
    while j<len(arr2):
        if not union or union[-1]!=arr2[j]:
            union.append(arr2[j])
        j+=1
    return union
print("optimal:",uni1(arr1,arr2))