# Concepts Used
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
speed = [99,86,87,88,111,86,103,87,94,78,77,85,86]
x = np.mean(speed)
print('Mean: ',x)
x = np.median(speed)
print('Median: ',x)
x = stats.mode(speed)
print('Mode: ',x)
# Standard Deviation,Average Deviation of Data Point from Average
x = np.std(speed)
print('Standard Deviation: ',x)
# Variance = Standard Deviation^2
x = np.var(speed)
print('Variance: ',x)
#Percentile
ages = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]
x = np.percentile(ages, 75)
print('Top 75%: ',x)

#Data Distribution
x = np.random.uniform(0.0,5.0,250)
plt.hist(x,5)
plt.show()
x = np.random.uniform(0.0, 5.0, 100000)
plt.hist(x, 100)
plt.show()
x = np.random.normal(5.0,1.0,100000)
plt.hist(x, 100)
plt.show()

#scatter
x = np.random.normal(10,2,10000)
y = np.random.normal(10,2,10000)
plt.scatter(x,y)
plt.show()
