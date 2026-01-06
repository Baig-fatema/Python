import random
#secrete Language encoding and decoding
def Encode(word):
    l=len(word)
    if l<3:
        word=word[::-1]  #reverse
        return word
    else:
        #removing first word from the word and than adding to the end
        word=word[1:]+word[0]
        #random word
        #adding the random word at starting
        r=""
        for i in range(3):
            r+=(random.choice("abcdefghijklmnopqrstuvwxyz"))
        r+=word
        word=r
        #adding three random char at the end of the string
        r=""
        for i in range(3):
            r+=random.choice("abcdefghijklmnopqrstuvwxyz")
        word+=r    
        return word
def Decode(word):
    if len(word)<3:
        return word[::-1]
    else:
       again_modified = word[3:-4]
       modified_decode = word[-4]
       modified=again_modified+modified_decode 
       l=modified[-1:] #removingthe las char
       modified=l+modified
       modified=modified.rstrip(modified[-1]) #delting the last char
       return modified
choice=input("Enter you want to encode or decode. \n enter E for encode and D for Decode:  ")
word=input("Enter the word you want to encode or decode.")
if(choice=="E" or choice=="e"):
    enc=Encode(word)
    print("Encode:  ",enc)
elif(choice=="D" or choice=="d"):
    dec=Decode(word)
    print("decodin: ",dec)
else:
    print("Invalid Choice..")
sen=input("Enter any sentence: ")
word=sen.split(" ")
# print(word)

print("Encoding the Sentense: ")
msg=""
for i in word:
    msg+=Encode(i)+" "
print(msg)    
print("decoding the msg: ")
word=msg.split(" ")
msg=""
for i in word:
    msg+=Decode(i)+" "
print(msg)    

