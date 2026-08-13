# Labels
import numpy as np
from numpy import random
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns
# data 
x = np.array([80, 85, 90, 95, 100, 105, 110, 115, 120, 125])
y = np.array([240, 260, 280, 300, 320, 340, 360, 380, 400, 420])
# Font Info
f1 = {'family':'monospace','color':'black','size':'15'}
f2 = {'family':'monospace','color':'green','size':'10'}
plt.plot(x, y,'o--c',ms = 5,mec  = 'c')
plt.title("Sports Data", fontdict=f1,loc = 'left') # font dict to call font,loc = location
plt.xlabel("Average Pulse", fontdict =f2)
plt.ylabel("Calorie Burnage", fontdict = f2)
# Grid , Axis default is both
plt.grid(c = 'black',lw = '1',axis = 'both') # Add gridlines
plt.show()

#Multiple Plots
#Syntax plt.subplot(rows, cols, index, **kwargs)
#plot 1:
x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])
plt.subplot(2, 1, 1)
plt.plot(x,y)
plt.title('Plt 1')
#plot 2:
x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])
plt.subplot(2, 1, 2)
plt.plot(x,y)
plt.title('Plt 2')
plt.suptitle('All Graphs')
plt.show()

#Scatter Plots
#.scatter = .plot
colors = np.array(["red","green","blue","yellow","pink","black","orange","purple","beige","brown","gray","cyan","magenta"])
x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
plt.scatter(x, y, c = colors)
x = np.array([2,2,8,1,15,8,12,9,7,3,11,4,7])
y = np.array([100,105,84,105,90,99,90,95,94,100,79,112,91])
plt.scatter(x, y, c = colors)
plt.show
# cmap for color
colors = np.array([0,10,20,30,40,50,60,70,80,90,100])
x = np.array([5,7,8,7,2,17,2,9,4,11,12])
y = np.array([99,86,87,88,111,86,103,87,94,78,77])
plt.scatter(x, y, c = colors,cmap='viridis')
x = np.array([2,2,8,1,15,8,12,9,7,3,11])
y = np.array([100,105,84,105,90,99,90,95,94,100,79])
plt.scatter(x, y, c = colors,cmap='viridis')
plt.colorbar() # To include colorbar in graph
plt.show()
# Custom marker size , alpha - opacity 
x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
sizes = np.array([20,50,100,200,500,1000,60,90,10,300,600,800,75])
plt.scatter(x, y, s=sizes,alpha=0.2)
plt.show()
# Random Array 
x = np.random.randint(100,size = (100))
y = np.random.randint(100,size = (100))
colors = np.random.randint(100,size = (100))
sizes = 10*random.randint(100,size = (100))
plt.scatter(x,y,c=colors,s=sizes,alpha=0.5,cmap='nipy_spectral')
plt.colorbar()
plt.show()


