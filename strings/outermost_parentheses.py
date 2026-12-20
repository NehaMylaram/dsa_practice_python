# remove outermost parentheses
''' we will be given a string of parentheses. we have to remove outermost paranthese of each primitive 
parentheses substring. s="(()) ()" divided : (())  | () remove outers => () | ' ' #empty'''

s="(())()"
# optimal -count approach(balances) TC-O(N) SC-O(1)
def remove_parentheses(s):
    result=[]
    count=0
    for i in range(len(s)):
        if s[i]=='(':
            if count>0:
                result.append(s[i])
            count+=1
        else:
            count-=1
            if count>0:
                result.append(s[i])
    return ''.join(result)
print(remove_parentheses(s))


#stack approach TC-O(N) SC-O(N)
def stack_approach(s):
    stack=[]
    result=[]
    for i in range(len(s)):
        if s[i]=='(':
            if stack:
                result.append(s[i])
            stack.append(s[i])
        else:
            stack.pop()
            if stack:
                result.append(s[i])
    return ''.join(result)
print("stack:",stack_approach(s))