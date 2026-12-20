# koko eating bananas
# koko is given h hours to eat all bananas in given piles
# each pile contains some banans
# we have to find 'k' (no.of banans per hour) so that koko can finish all banans in given h hrs

piles=[3,6,7,11]
import math
# brute   TC-O(max*n)  SC-O(1)
def koko(piles,h):
    for i in range(1,max(piles)+1):
        total=0
        for el in piles:
            total+=math.ceil(el/i)
            if total>h:
                break
        if total<=h:
            return i
    return -1
#print(koko(piles,8))

# 1 2 3 4 5 6 7 8 9 10 11
# np np p p p p p p p p  {np- not possible , p - possible}

# optimal  TC-O(n*logmax)  SC-O(!)
def koko1(piles,h):
    low=1
    high=max(piles)
    while low<=high:
        mid=(low+high)//2
        total=0
        for i in range(len(piles)):
            total+=(piles[i]+mid-1)//mid
            if total>h:
                break
        if total<=h:
            high=mid-1
        else:
            low=mid+1
    return low
piles1=[3,6,7,11]
print(koko1(piles1,5
))