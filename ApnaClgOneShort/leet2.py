#     /*
#      * 20. Valid Parentheses
# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
# An input string is valid if:
# Open brackets must be closed by the same type of brackets.
# Open brackets must be closed in the correct order.
# Every close bracket has a corresponding open bracket of the same type.
# Example 1:
# Input: s = "()"
# Output: true
# Example 2:
# Input: s = "()[]{}"
# Output: true
# Example 3:
# Input: s = "(]"
# Output: false
# */
def valid_paranthesis(l):
    open=[]
    end=[]
    isvalid=False
    for i in range(len(l)):
        if (l[i]=="{" or l[i]=="(" or l[i]=="["):
            open.append(l[i])
        elif(l[i]=="}" or l[i]==")" or l[i]=="]"):
            c=l[i]
            if(len(open)!=0):
                e=open.pop()
                if ((c=="}" and e=="{") or (c=="]" and e=="[" ) or (c==")" and e=="(")):
                    isvalid=True
                else:
                    isvalid=False 
            else:
                return False               
    return isvalid    
l="{([])}"
print(l,end=":")
isvalid=valid_paranthesis(l)
print(isvalid)
l="()[]{}"
print(l,end=":")
isvalid=valid_paranthesis(l)
print(isvalid)
l="[)]"
print(l,end=":")
isvalid=valid_paranthesis(l)
print(isvalid)
l="[))]"
print(l,end=":")
isvalid=valid_paranthesis(l)
print(isvalid)
                      