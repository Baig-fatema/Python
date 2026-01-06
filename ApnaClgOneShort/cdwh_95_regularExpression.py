import re  #inbuilt module
print("Regular Expression in python:")
# pattern=r"is"  
# p=r"[A-Z]+arathon:" 
# text='''For other uses, see Sport (disambiguation).

# Sport in childhood. Association football, shown above, is a team sport which also provides opportunities to nurture physical fitness and social interaction skills.

# The 2005 London Marathon: running races, in their various specialties, represent the oldest and most traditional form of sport.
# Sport is a form of physical activity or game.[1] Often competitive and organized, sports use, maintain, or improve physical ability and skills. They also provide enjoyment to participants and, in some cases, entertainment to spectators.[2] Many sports exist, with different participant numbers, some are done by a single person with others being done by hundreds. Most sports take place either in teams or competing as individuals. Some sports allow a "tie" or "draw", in which there is no single winner; others provide tie-breaking methods to ensure one winner. A number of contests may be arranged in a tournament format, producing a champion. Many sports leagues make an annual champion by arranging games in a regular sports season, followed in some cases by playoffs.

# Sport is generally recognised as system of activities based in physical athleticism or physical dexterity, with major competitions admitting only sports meeting this definition.[3] Some organisations, such as the Council of Europe, preclude activities without any physical element from classification as sports.[2] However, a number of competitive, but non-physical, activities claim recognition as mind sports. The International Olympic Committee who oversee the Olympic Games recognises both chess and bridge as sports. SportAccord, the international sports federation association, recognises five non-physical sports: bridge, chess, draughts, Go and xiangqi.[4][5] However, they limit the number of mind games which can be admitted as sports.[1] Sport is usually governed by a set of rules or customs, which serve to ensure fair competition. Winning can be determined by physical events such as scoring goals or crossing a line first. It can also be determined by judges who are scoring elements of the sporting performance, in'''
# match=re.search(pattern,text)
# print(match)
# match=re.search(p,text)
# print(match)
#regular expression is used to fetch the information from the string
#it can detect the presence or obsence of the text by matching it with perticular pattern
#re module is used to regular expression
#re module has basic function search (pattern,String)
#used to fint he matching pattern
#used for mobile numbers matching
#emial verification
#used for website scrabing data

#meta characters in regex
# \ used to drop the special meaning
# [] chracter class
# ^ match the begining
# $ math the end
#    . match the char except the newline
#    * any number of ocuurences
#    + one or more ocuurences
#    {} indicate no.of occurences
#    ()  enclose the group of regex
a="charlie and coa cja chocolate factory"
b="fatema.baig@gmail.com"
c="hello"
d="xyz"
print("Meta char : \\ used to drop special seq")
match=re.search(r"\.",b)  # occurence of . in b
print(match)
print("meta char: [] represent the char set")
match=re.search(r"[@]",b)  # occurence of @ in b
print(match)
match=re.findall(r"l",c)  #find multiple occurence
print(match)

print("meta char: ^ find begin")
match=re.search(r"^f",b)  # occurence of first char in b
print(match)
match=re.search(r"^h",c)  # occurence of first char in b
print(match)
match=re.search(r"^a",a)  # nonne no word is starting from a in the string a
print(match)
print("meta char: $ find ending")
match=re.search(r"$o",b)  
print(match)
print("meta char: . match any charset ")
match=re.findall(r"c.a",a)  #search for word which contain c starting and a 
print(match)
print("meta char: | OR ")
match=re.findall(r"cha|fac",a)  
print(match)
match=re.findall(r"xy|ab",d)  
print(match)
print("meta char: ? search tje zero or 1 occurence ")
s="chaaaz chart chachaplin fart chaaat chat"
match=re.findall(r"ch?a",s)  
print(match)
print("meta char : * fnd all occurence")
match=re.findall(r"ch*a",s)  
print(match)
print("meta char : + fnd one or more occurence")
s="xyz,xxyz,xyzz,yz,xxzzy,xyxyxy,zyz,xxxyyz,xxxxxz,xyzz,xxyz"
match=re.findall(r"xy+z",s)  
print(match)
print("meta char : {} indicate number of  occurence")
match=re.findall(r"x{2,4}",s)   #x 2 se 4 barr occure kar raha ho
print(match)
print("meta char : () enclose pattern")
match=re.findall(r"(x|y)+z",s)  
print(match)


