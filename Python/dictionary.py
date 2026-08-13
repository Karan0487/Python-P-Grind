# Dictionary,No Duplicate keys
# Basic Syntax dict= {key:value,}
dict1 = dict(Name = "Karan",Surname ="chavan")
thisdict = {
  "brand": "Ford",
  "electric": False,
  "year": 1964,
  "colors": ["red", "white", "blue"]
  }
def basicsyntax():
  print(thisdict)
  print("Brand:",thisdict["brand"])
  print("length:",len(thisdict))
  print("type:",type(thisdict))
  # Dictionary Creation thru dict function
  dict1 = dict(name='john', age=36, country='Norway')
  print(dict1)
basicsyntax()
  # accessing variable
  # getting keys,values,
def calling_editing_values():
  a = thisdict["brand"]
  b = thisdict.get("year")
  x = thisdict.keys()
  y = thisdict.values()
  print(a, "\n", b, "\n","keys:", x, "\n","values:", y)
  thisdict["year"]=2000
  print (thisdict["year"])
  z = thisdict.items()
  print (z)
  if "electric" in thisdict:
    print("Yes, electric is one of the keys in the thisdict dictionary")
  thisdict.update({"year":2010})
  # update, thisdict[]=.... can be used to add items also 
  thisdict.pop("year")
  # pop removes last key,value by default if unspecified
  print (thisdict)
  # del can also delete entire dictionary
  del thisdict["colors"]
  print (thisdict)
  thisdict.popitem()
  print(thisdict)
  # Clear to Empty A dictionary
  thisdict.clear()
  print (thisdict)
calling_editing_values()

def loop_copy():
  thisdict1 = dict(brand = "tata",name = "nexon",year = 2023)
  #for keys
  for x in thisdict1:
    print(x)
  #for values
  for x in thisdict1:
    print(thisdict1[x])
  # OR
  for x in thisdict1.values():
    print(x)
  # for keys
  for x in thisdict1.keys():
    print (x)
  for x,y in thisdict1.items():
    print(x,y)
  nexon = thisdict1.copy()
  print (nexon)
  # nexon = dict(thisdict) also works
loop_copy()

def nested_dict():
  myfamily = {
    'child1': {
      'name' : 'raunak',
      'surname' : 'singh',
      'birthday' : '22 April'
    },
    'child2' : {
      'name' : 'karan',
      'surname' : 'chavan',
      'birthday' : '4 August'
    }
  }
# alternate method
  child1 = {
    "name" : "emil",
    "year" : 2010
  }
  child2 = {
    "name" : "tobias",
    "year" : 2011
  }
  family2 = {
    "child1" : child1,
    "child2" : child2
  }
  print (myfamily["child1"]["name"])
  # loop thru nested dicts
  for x , obj in family2.items():
    print (x)
    for y in obj:
      print(y + ':', obj[y])
nested_dict()

# addition dictionary functions
# fromkeys()
# all keys are assigned a same value,default value none
def fromkey():
  x = (1,2,3)
  y = ('a','b','c')
  keydict = dict.fromkeys(x,y)
  print (keydict)
  keydictempty = dict.fromkeys(x)
  print (keydictempty)
fromkey()
# .setdefault,if specified key doesnt exist it puts the key and value at the end,if key exists theres no effect of value
def defaultdict():
  car = {
    'brand' : 'Chevy',
    'name' : 'Camaro',
    'year' : 1968
  }
  x = car.setdefault('name','mustang')
  print (x)  
  print (car)
  y = car.setdefault('variant','ZX V8')
  print (y)
  print (car)
defaultdict()
