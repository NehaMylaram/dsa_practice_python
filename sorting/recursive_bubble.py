#recursive bubble sort      TC-O(n2)  SC-O(n) cauz-bubble_sort() and bubble()
# we use recursion for swapping and for passes
#in bubbel sort n els arrhas n-1 passes
def recurse(arr,n):
    if n==1:
        return
    def bubble(i):
        if i==n-1:
            return
        if arr[i]>arr[i+1]:
            arr[i],arr[i+1]=arr[i+1],arr[i]
        bubble(i+1)
    bubble(0)
    recurse(arr,n-1)
arr=[4,7,2,1,3]
recurse(arr,len(arr))
print(arr)