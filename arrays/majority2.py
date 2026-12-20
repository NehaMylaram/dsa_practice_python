arr=[1,1,1,3,3,2,2,2]
#brute  TC-O(n2)  SC-O(1)
# check each el count should avoid already checked once maintain a seen. count > n//3
def major(arr):
    ans=[]
    seen=[]
    for i in range(len(arr)):
        count=1
        if arr[i] in seen :
            continue
        seen.append(arr[i])
        for j in range(i+1,len(arr)):
            if arr[i]==arr[j]: 
               count+=1
        if count>len(arr)//3:
            ans.append(arr[i])
    return ans
#print(major(arr))

#better   TC-O(n)  SC-O(n)
def major1(arr):
    hash_map={}
    ans=[]
    for el in arr:
        hash_map[el]=hash_map.get(el,0)+1
    for el in hash_map:
        if hash_map[el]>len(arr)//3:
            ans.append(el)
    return ans
#print(major1(arr))


#optimal  TC-O(n)  SC-O(1)
def major2(arr):
    count1=0
    count2=0
    el1,el2=0,0
    ans=[]
    for i in range(len(arr)):
        if count1==0 and el2!=arr[i]:
            el1=arr[i]
            count1=1
        elif count2==0 and el1!=arr[i]:
            el2=arr[i]
            count2=1
        elif el1==arr[i]:
            count1+=1
        elif el2==arr[i]:
            count2+=1
        else:
            count1-=1
            count2-=1
    c1=0
    c2=0
    for i in range(len(arr)):
        if el1==arr[i]:
            c1+=1
        elif el2==arr[i]:
            c2+=1
    if c1>len(arr)//3:
        ans.append(el1)
    if c2>len(arr)//3:
        ans.append(el2)
    return ans
print(major2(arr))
            