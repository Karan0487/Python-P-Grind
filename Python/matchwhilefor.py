# match
def matchexp():
    x = 5 
    match x:
        case 1:
            print(1)
        case 5:
            print(5)
# if no case matching then 
        case _:
            print("not a number")
    day = 4 
    match day:
        case 1|2|3|4|5:
            print('Weekday')
        case 6|7:
            print('Weekend')
matchexp()
def matchif():
    month = int(input("Enter Month no:"))
    day = int(input("Enter Day:"))
    match day:
        case 1 | 2 | 3 | 4 | 5 if month == 1:
            print("A weekday in January")
        case 1 | 2 | 3 | 4 | 5 if month == 2:
            print("A weekday in February")
        case 1 | 2 | 3 | 4 | 5 if month == 3:
            print("A weekday in March")
        case 1 | 2 | 3 | 4 | 5 if month == 4:
            print("A weekday in April")
        case 1 | 2 | 3 | 4 | 5 if month == 5:
            print("A weekday in May")
        case _:
            print("No match")
def while_():
    i=1
    while i<6:
        print(i)
        i+=1
    else: print("i is no bigger than 6")
while_()
def for_():
    # for loops to loop lists
    fruits = ['Apple','Banana']
    for x in fruits:
        print(x)
    for x in 'banana':
        print(x)
    adj = ["red", "big", "tasty"]
    for x in adj:
        for y in fruits:
            print(x, y)     
# You can put pass as a placeholder in loops
for_()