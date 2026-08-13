class classtut: 
    x='Class Property'
c123 = classtut()
c234 = classtut()
print(c123.x)
print(c234.x)
del c123
# __init__ method
class employee:
    company = 'COG'
    def __init__(self,name,age=18):
        self.n=name
        self.a=age
    def greet(self):
        print("Welcome back,",self.n)
e1 = employee('Employee 1',34)
print(e1.n," ",e1.a)
e2 = employee('Employee 2')
print(e2.n," ",e2.a)
e2.greet()
print(classtut.x)
# Anything Can Be Used In Place Of Self
class CAR:
    objec='Car'
    def __init__(x,name,brand,year=2000):
        x.n=name
        x.b=brand
        x.y=year
    def displayinfo(x):
        return(f"Name:{x.n} Brand:{x.b} Year:{x.y}")
    def want_to_buy(x):
        a = x.displayinfo()
        print("Do You Want to Buy\n"+a)
c1=CAR('Corolla','Toyota')
e=c1.displayinfo()
c2=CAR('Mustang','Ford','2024')
print(e)
c2.want_to_buy()
print(c2.objec)
CAR.objec='Bike'
print(c1.objec)
CAR.engine='V8'
print(c1.engine)
# __str__ method , Control What is returned when the class variable is called 
class employee2(employee):
    pass
e3=employee2('Employee 3')
e3.greet()
class employee3(employee):
# Child Class INIT overrides 
    def __init__(self,name,salary,age):
        self.n=name
        self.salary=salary
        self.a=age
e4=employee3('Employee 4',34500,45)
r = e4.salary
print(r)
# to add parents init in child class,
class employee4(employee):
    def __init__(self,work,salary,name):
        employee.__init__(self,name,age=18)
# instead of employee,super() can also be used
class Person():
    def __init__(self,fname,lname):
        self.fname = fname
        self.lname = lname
class grad(Person):
    def __init__(self,fname,lname,year=2026):
        super().__init__(fname,lname)
        self.graduationyear = year
    def graduate(self):
        print(f"Congrats For Graduating,{self.fname} {self.lname} To Class Of {self.graduationyear}")
g1 = grad('Karan','Chavan')
g1.graduate()

# Class Polymorphism
class Vehicle:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Drive!")

class Car(Vehicle):
  pass

class Boat(Vehicle):
  def move(self):
    print("Sail!")

class Plane(Vehicle):
  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang")       #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747")     #Create a Plane object

for x in (car1, boat1, plane1):
  print(x.brand,end = " ")
  print(x.model,end = " ")
  x.move()

# encapsulation
class person2():
    def __init__(self,name,age):
        self.name = name
        self.__age = age
    def age(self): #to access private property function needed
        return self.__age
    def set_age(self,age): #to modify private property function
        if age > 0:
            self.__age = age
        else:
            print("Age must be positive")
p1 = person2("Tobias",25)
print(p1.age())
p1.set_age(26)
print(p1.age())

# Encapsulation of function/method,only can be used in the class
class Calculator:
  def __init__(self):
    self.result = 0

  def __validate(self, num):
    if not isinstance(num, (int, float)):
      return False
    return True

  def add(self, num):
    if self.__validate(num):
      self.result += num
    else:
      print("Invalid number")

calc = Calculator()
calc.add(10)
calc.add(5)
print(calc.result)
# calc.__validate(5) # This would cause an error

#Name Mangling
class Person:
  def __init__(self, name, age):
    self.name = name
    self.__age = age

p1 = Person("Emil", 30)

# This is how Python mangles the name:
print(p1._Person__age) # Not recommended!

# Inner Classes
class Outer:
  def __init__(self):
    self.name = "Outer"

  class Inner:
    def __init__(self):
      self.name = "Inner"

    def display(self):
      print("Hello from inner class")

outer = Outer().Inner()
outer.display()

class Car:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model
    self.engine = self.Engine()

  class Engine:
    def __init__(self):
      self.status = "Off"

    def start(self):
      self.status = "Running"
      print("Engine started")

    def stop(self):
      self.status = "Off"
      print("Engine stopped")

  def drive(self):
    if self.engine.status == "Running":
      print(f"Driving the {self.brand} {self.model}")
    else:
      print("Start the engine first!")

car = Car("Toyota", "Corolla")
car.drive()
car.engine.start()
car.drive()
