    # /*
    #  * Write a function to find the longest common prefix string amongst an array of
    #  * strings.
    #  * If there is no common prefix, return an empty string "".
    #  * Example 1:
    #  * Input: strs = ["flower","flow","flight"]
    #  * Output: "fl"
    #  */
def long_commom_prefix(s):
    bg=""
    res=""
    if(len(s)==0):
        return ""
    first=s[0]
    c=0
    f=first[0:c+1]
    # print(f)
    bg+=f 
    while True:
            for i in range(len(s)):
                if s[i].startswith(bg):
                    bg=bg
                else:
                    return res  
            res=bg
            c=c+1
            bg=first[0:c+1]    
                                 
l=["flower","flow","flight"]
cp=long_commom_prefix(l)
print(l)
print("Longest Common Prefix is:",cp)
l=["Fatema","Fatrhan","Fatzal"]
cp=long_commom_prefix(l)
print(l)
print("Longest Common Prefix is:",cp)
l=["amena","Juhi","Ruhi"]
cp=long_commom_prefix(l)
print(l)
print("Longest Common Prefix is:",cp)

