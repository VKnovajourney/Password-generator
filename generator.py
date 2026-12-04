import secrets
import string

letter = string.ascii_lowercase
letters = string.ascii_uppercase
digits =string.digits
special =string.punctuation
all_chars = letter+letters+digits+special

print("=============Generate Password=============")
n= int(input("Enter the length required : "))

password= ''.join(secrets.choice(all_chars).strip() for _ in range(n))
print("Password : ", password,"\nlength : ",len(password))