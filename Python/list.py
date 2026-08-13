# Access Like Array IN C 
tl = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(tl[2:5])
print(tl[-4:-1])
if "apple" in tl:
  print("Yes, 'apple' is in the fruits list")
# use array access in rev
tl_2 = ["apple", "banana", "cherry"]
tl_2[1:3] = ["watermelon"]
print(tl_2)
tl_3 = ["apple", "banana", "cherry"]
tl_3.insert(2, "watermelon")
print(tl_3)
tl_4 = ["apple", "banana", "cherry"]
tl_4[1] = "blackcurrant"
print(tl_4)
#Exception: while inserting multiple variables using                                   , Instead of usual 0,1,2,3,4... order its 1,2,3,4,5......
tl_5 = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
tl_5[1:3] = ["blackcurrant", "watermelon"]
print(tl_5)
tl_6 = ["apple", "banana", "cherry"]
tl_6.insert(2, "watermelon")
print(tl_6)
tl_7 = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
tl_7.extend(tropical)
print(tl_7)
  