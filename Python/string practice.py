a,b = (str(input("Enter Your 2 Words:\t"))).split()
a = a.lower()
b = b.lower()
a1 = a[::-1]
if (a==a1):
    print ("1st world is a palindrome\n")
else:
    print ("Not a palindrome\n")
if (a==b):
    print ("Both Words are Same")
else:
    print ("Not same")
c = a+b
print(f"{a}+{b}={c}")
d =(f" Dad:Dad {a},{b},{c} ")
print (d)
d=d.strip()
print (d)
e=d.split(":")
print (e)
d=d.replace("a", "!")
print (d)