# we have to return max nested parentheses
s='((())())'    # 3
def max_nesting(s): TC-O(N) SC-O(1)
    max_depth=0
    count=0
    for ch in s:
        if ch=='(':
            count+=1
            max_depth=max(max_depth,count)
        else:
            count-=1
    return max_depth
print(max_nesting(s))