#insertion sort -- shifting and inserting   TC-O(n2)  SC-O(1)
#take an el and put it in its crt position 
arr=[14,9,15,12,6,8,13]
def insert(arr):
    for i in range(1,len(arr)):
        current=arr[i]
        j=i-1
        while j>=0 and arr[j]>current:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=current
    print(arr)
insert(arr)
