import random
import string  #containt all the alphabates A-Z or a_z
print("********** PASSWORD GENERATOR **********************")
# print(string.ascii_letters)
# print(string.ascii_lowercase)
# print(string.ascii_uppercase)
# print(string.digits)
# print(string.punctuation)
str=string.ascii_letters+string.digits+string.punctuation
#print(str)
# seq=random.choice(str)  #give the random sequence from give data
#print(seq)
passwordleng=8
password=""
for i in range(passwordleng):
    seq=random.choice(str)
    password+=seq

print("Generated Password: ",password) 