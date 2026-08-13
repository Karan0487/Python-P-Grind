# Value Logical Conditions
def math():
    a = 23
    b = 43
    print(a == b)
    print(a != b) # not equal 
    print(a < b)
    print(a <= b) # equal or smaller
    print(a > b)
    print(a >= b) # equal or bigger
math()
def ifelse():
    # if 
    is_logged_in = True
    if is_logged_in:
        print("Welcome back!")
    # elif,first condition that comes true will be executed
    # else when none of the above conditions are true
    marks = 75
    if marks >=90: print("O Grade") # can put statement beside if theres only 1 statement
    elif marks >=80:
        print("A+ Grade")
    elif marks >=70:
        print("A Grade")
    else:
        print("B Grade")
    a = 2
    b = 3
    # Same Line If else if 1 statement
    # Syntax (variable = value_if_true if condition else value_if_false)
    print("A") if a > b else print("B")
    username = input("Enter Username:")
    # if username has value use it else guest
    display_name = username if username else "Guest"
    print("Welcome,", display_name)
ifelse()
def logicalop():
    a = 342 
    b = 321
    c = 231
    print (a > b and b > c)
    print (a > b or b < c)
    if not a < b:
        print("A Bigger than B")
    # Combining Multiple Operators
    attendance = 54
    is_mathclass = True 
    is_weekend = True 
    if (attendance>50 and is_mathclass) or is_weekend:
        print ("chutti time")
    # Examples
    while True:
        username1 = input("Enter Username:")
        password1 = input("Enter Password:")
        is_verified = True
        username = 'Karan'
        password = 'Karan1234'
        if (username1 == username) and (password1 == password) and is_verified:
            print("Login Successful")
            break
        else:
            print('Login Failed')
logicalop()
def nestedif():
    score = int(input("Enter Score:"))
    attendance = int(input("Enter Attendance:"))
    submitted = True
    if score >= 40:
        if attendance >= 50:
            if submitted:
                print("Pass")
            else:
                print("Pass,Missing Assignment")
        else:
            print("Pass With Low Attendance")
    else:
        print("Fail")    
nestedif()  
# pass is used as a placeholder for skipping
def pass_condition():
    a = 33 
    b = 200
    if b>a : 
        pass
pass_condition()