import matplotlib 
print (matplotlib.__version__)
import matplotlib.pyplot as plt
import numpy as np
xpoints = np.array([1,2,6,8])
ypoints = np.array([3,8,1,10])
plt.plot(xpoints,ypoints,'o') #o means rings
plt.show()
ypoints = np.array([3, 8, 1, 10, 5, 7])
plt.plot(ypoints,marker = 'o',) # theres a lot of different markers
plt.show()
# fmt syntax, marker,line,color

#marker
plt.plot(ypoints, 'o--g',ms = 20,mec  = 'r',mfc = 'b') # ms = marker size,mec = marker outline color,mfc = market inside color
# Color Hex Codes Can Also be Used 
plt.show()

#line
plt.plot(ypoints,ls = '--',c = 'r',lw = '15')# ls/linestyle , c=linecolor, lw = linewidth
ypts2 = np.array([4,7,2,5])
plt.plot(ypts2,ls = ':',c = 'c',lw = '5')
plt.show()
# For Only Y values Plot seperately , for X,Y pairs Single Plotting Is Fine
x1 = np.array([0, 1, 2, 3])
y1 = np.array([3, 8, 1, 10])
x2 = np.array([0, 1, 2, 3])
y2 = np.array([6, 2, 7, 11])
plt.plot(x1, y1, x2, y2)
plt.show()


