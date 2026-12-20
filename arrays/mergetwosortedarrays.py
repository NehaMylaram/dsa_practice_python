#merge two sorted arrays
def merge(arr1,arr2):
    arr3=[]
    i=0
    j=0
    while i<len(arr1) and j<len(arr2):
        if arr1[i]<=arr2[j]:
            arr3.append(arr1[i])
            i+=1
        else:
            arr3.append(arr2[j])
            j+=1
    while i<len(arr1):
        arr3.append(arr1[i])
        i+=1
    while j<len(arr2):
        arr3.append(arr2[j])
        j+=1
    for i in range(len(arr1)):
        arr1[i]=arr3[i]
    for i in range(len(arr2)):
        arr2[i]=arr3[len(arr1)+i]
    return arr1, arr2
arr1=[1,4,7]
arr2=[2,3,6]
#print(merge(arr1,arr2))


#better
def merge2(arr1,arr2):
    for i in range(len(arr1)):
        if arr1[i]>arr2[0]:
            arr1[i],arr2[0]=arr2[0],arr1[i]
        arr2.sort()
    return arr1,arr2
arr1=[1,4,7]
arr2=[2,3,6]
#print(merge2(arr1,arr2))

#optimal
arr1=[1,4,7]
arr2=[2,4,6]
length=len(arr1)+len(arr2)
gap=ceil(length/2)
while gap>0:
    left=0
    right=left+gap
    while right<length:
        