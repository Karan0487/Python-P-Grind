import numpy as np
from numpy import random
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns
x = np.array(["A", "B", "C", "D"])
y = np.array([3, 8, 1, 10])
plt.bar(x,y)
plt.show()
x = ["Apples","Bananas"]
y = [400, 350]
plt.bar(x,y,width = 1.2) #Default width = 0.8
plt.show()
#Horizontal Bar
x = ["Apples","Bananas"]
y = [400, 350]
plt.barh(x,y,color = 'red',height = 0.5)
plt.show()

#histogram 
x = np.random.normal(170, 10, 250)
plt.hist(x)
plt.show()

#pie charts
y = np.array([10,15,20,30,25])
x = ['Apple','Banana','Cherry','Dates','Eggplant']
z = [0,0,0,0.4,0]
color = ["#BB1F00",'yellow',"#FF2A00","#560E00",'Purple']
plt.pie(y,labels=x,startangle= 45,explode = z,shadow = True,colors = color)
plt.legend(title = '5 Fruits:')
plt.show()



