# to print 2nd sentence same line 
print("Hello World!", end=" ")
# for paragraphs, line by line,add 1 " for every line wrote,any indentations given will be visible in output
print("""
    Line 1: This is a multiline string.
Line 2: It preserves your formatting.
Line 3: No special characters needed.
      """)
#variables
#assign multiple values 
x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)
a = b = c = "Orange"
print(a)
print(b)
print(c)
#lists can also be easily accessed 
mi = ['Mumbai','Indians']
d,e = mi 
print (d)
print (e)
# + can be used to output side by side instead of ,
print (d+e)
#global used to make a variable specified in function usable anywhere,can also edit global functions specified before
x = "awesome"
def myfunc():
  global x
  x = "fantastic"
myfunc()
print("Python is " + x)

