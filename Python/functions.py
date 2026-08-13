
def printhelloworld():
     print("Hello World")
printhelloworld()
printhelloworld()
    # parameter,arguments
def printname(name,surname):# parameter,Variable in function while creating
     print('Hello',name)   
printname('Karan',"Chavan")# argument,Actual Value Used when Calling Function
    # no. of parameters = no. of arguments, else error
    
    # default value for parameter if none given
def age(x=18):
     if x>=18:
          print("Age Above 18")
     else:
          print('Below 18')
age(13)
age(20)
age()
     # Key = Value, you can assign parameter directly in function call,order doesnt matter
def power(a,b):
     print(a**b)
power(b=5,a=2)
     # can mix positional,Key = Value Function, Positional must be before key value 
def fullname(name,mdname,surname):
     print(name,mdname,surname)
fullname("Karan",surname='Chavan',mdname='Mahesh')
     # list in argument
def my_function(fruits):
     for fruit in fruits:
          print(fruit)
my_fruits = ["apple", "banana", "cherry"]
my_function(my_fruits)
     # dictionary in argument
def my_function(person):
     print("Name:", person["name"])
     print("Age:", person["age"])
my_person = {"name": "Emil", "age": 25}
my_function(my_person)
     # to assign a value
def add1(a,b):
     return a+b
c = add1(4,5)
print(c)
     # you can also return other data type 
def returnxy():
     return (10,20)
x,y = returnxy()
print(x)
print(y)
     # positional only arguments
def positional(sting,/):
     print('Lal',sting)
positional('sting') # using key = value causes error
     # keyword only arguments
def keyword(*,sting):
     print("Blue",sting)
keyword(sting = 'sting')
     # combining pos. only and keyword only
def combin(name,middlename,/,*,surname,rollno):
     return (name+middlename+surname+rollno)
x = combin('Karan','Mahesh',rollno='19',surname='Chavan')
print (x)
     # allowing unknown number of arguments
     # *args for accepting unknown positional arguments
     # turns the arguments into a list
def mykids(*kids):
     print('youngest kid is:',kids[1])
mykids('raunaq','fantasty','amba')
     # *arg with regular positional argument
def greeting(greeting,*name):
     for x in name:
          print(greeting,x)
greeting('good morning:','allu','karan')
     # example 
def biggest(*numbers):
     if len(numbers) == 0:
          return None
     maxnum = numbers[0]
     for x in numbers:
          if x > maxnum:
               maxnum = x 
          else:
               pass
     return maxnum
print(biggest(134134,234,5366,343321,2,3))
     # **kwargs allows for unknown amt of keyword arguments
     # while using kwargs the data in keyword data is converted into dictionary
def information(username,**details):
     print('Username:',username)
     print('Additional Details')
     for key,value in details.items():
          print(" ",key,':',value)
information('amba subhash',birthday = '4 Aug 2007',acc_age = '2 years')
     # combining normal,*args,*kwargs
def userinfo(title,*arg,**kwarg):
     print('Title:',title)
     print('Positional Arguments:',arg)
     print('Keyword Arguments:',kwarg)
userinfo("userinfo","Subhash","Chadda",Criminal = 'Number 1',Wanted = '5 Star')
     #unpacking arguments * list ** dictionary
def add(a,b,c):
     return a+b+c
nums=[245,234431,413]
print(add(*nums))
def my_function(fname, lname):
     print("Hello", fname, lname)
person = {'fname': "Emil", 'lname': "Refsnes"}
my_function(**person)
     # Scope, a variable is only available inside the region its created in.
y = 5 
def myfunc():
     y = 4
     print (y)
myfunc()
print(y)
# Global,Note global doesnt work if the function is in another function
def myfunc2():
     global y
     y = 100
myfunc2()
print(y)
# Non Local,If you use the nonlocal keyword, the variable will belong to the outer function
def nonlocal_1():
     x = 1
     def nonlocal_2():
          nonlocal x 
          x = 'hello'
     nonlocal_2()
     return x 
print (nonlocal_1())
# LEGB Rule
#Python follows the LEGB rule when looking up variable names, and searches for them in this order:

# 1]Local - Inside the current function
# 2]Enclosing - Inside enclosing functions (from inner to outer)
# 3]Global - At the top level of the module
# 4]Built-in - In Python's built-in namespace

# Decorators
def changecase(func):
     def inner():
          return func().upper()
     return inner
@changecase
def sally():
     return 'Sally'
print(sally())
def changecase2(func1):
     def inner(x):
          return func1(x).upper()
     return inner
@changecase2
def speed(x):
     return "I am speed " + x
print(speed("Mcqueen"))
# to allow for any number of arguments
def changecase3(func2):
     def inner(*args,**kwargs):
          return func2(*args,**kwargs).upper()
     return inner
@changecase3
def case3(*args,**kwargs):
     name1 = ""
     for x in args:
          name1 += x
     for x in kwargs.values():
          name1 += x
     return name1
print (case3('Lal','Sting','Chadda',a="Hood",b="Irony"))
# Decorator with Own Argument,just make nest it into another function
def changecase4(n):
     def changecase(func):
          def inner():
               if n == 1: a = func().lower()
               else: a = func().upper()
               return a 
          return inner
     return changecase
@changecase4(1)
def linus():
     return "Linus"
print (linus())
# multiple decorators, order is function,then decorator above it,then decorator above it.
def multidec():
     def changecase(func):
          def inner():
               return func().upper()
          return inner
     def greeting(func):
          def inner():
               return 'Hello ' + func() + ' Have A good Day!'
          return inner
     @changecase
     @greeting
     def tobias():
          return 'Tobias'
     print(tobias())
multidec()
# Function Metadata 
# Normally Function Name 
print(multidec.__name__)
# Decorated Functions Report Different  
print(linus.__name__)
# To Keep Original Metadata
import functools
def functoll():
     def changecase(func):
# Add @functools.wraps to 1st line in decoration function
          @functools.wraps(func)
          def myinner():
               return func().upper()
          return myinner
     @changecase
     def myfunction():
          return "Have a great day!"
     print(myfunction.__name__)
functoll()

#lambda function, Syntax : funcname = lambda argument : [function]
x = lambda a,b : a*b
print(x(5,6))
def multiply(n):
  return lambda a : a * n
mydoubler = multiply(2)
print(mydoubler(11))
mytripler = multiply(3)
print(mytripler(11))
#using map to split items in a list
numbers = [1,2,3,4,5]
doubled = list(map(lambda x:x*2, numbers))
print (doubled)
#filter in lambda
multiple_4 = list(filter(lambda x:x%4 ==0,doubled))
print(multiple_4)
# sorting using lambda
stud = [('E',1),('D',4),('C',3),('B',2)]
sort_stud = sorted(stud, key=lambda x:x[0]) #sorts by default method
print(sort_stud)
words = ["apple", "pie", "banana", "cherry"]
sort_word= sorted(words, key=lambda x:len(x))
print (sort_word)
# Recursion,Calling a function inside a function to make a loop
def countdown(x):
     if x<=0:
          print('Done!')
     else:
          print(x)
          countdown(x-1) 
countdown(10)
# Recursion, Base - A condition that stops the recursion
#            Recursive - The function calling itself with a modified argument
def factorial(x):
     if x == 0 or x == 1: # Base
          return 1
     else: # Recursive
          return x*factorial(x-1)
print(factorial(5))
def fibonacci(n):
     if n <= 1:
          return n 
     else: 
          return fibonacci(n-1) + fibonacci(n-2)
print (fibonacci(10))
#0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144.....
#Recursion with List
def sum_list(numbers):
     if len(numbers) == 0:
          return 0 
     else:
          return numbers[0] + sum_list(numbers[1:])
numlist = [314,23,2312,3]
print(sum_list(numlist))

# Function Generator

#Yield-
def generator():
     yield 1 
     yield 2 
for x in generator():
     print(x)

def countup(x):
     count = 1 
     while count <= x:
          yield (count)
          count+=1
for x in countup(5):
     print (x,end = " ")

#next w/ generators
def mil():
     y = ['A','B','C']
     for i in y:
          yield x
g = mil()
print(next(g))
print(next(g))
print(next(g))
# Using Generator To not use list
total = sum(x * x for x in range(10))
print(total)
def fibonacci():
     a,b = 0,1
     while True:
          yield a 
          a,b = b,a+b
fib = fibonacci()
for i in range(15):
     print(next(fib),end = " ")
# Send Variables to generator,and close using close
def recieved():
     try:
          while True:
               x = yield
               print('Recieved',x)
     finally:
          print('Reciever Closed')
gen = recieved()
next(gen)
gen.send("Sent")
gen.send("Generator")
gen.close()

# Functions Complete