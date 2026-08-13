# Data Cleaning
# Bad data could be:
#  Empty cells
#  Data in wrong format
#  Wrong data
#  Duplicates
import pandas as pd
import numpy as np
from numpy import random
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns
x = pd.read_csv('C:/Users/KC/Downloads/data.csv')
y = x.dropna()
print(y.to_string())
#print(x.info())
#print(y.info())
# to edit same dataframe
# x.dropna(inplace=True)

# to add value in empty
x = pd.read_csv('C:/Users/KC/Downloads/data.csv')
x.fillna(130,inplace=True)
y = x.fillna({'Calories' : 130})

x = pd.read_csv('C:/Users/KC/Downloads/data.csv')
y = x["Calories"].mean() #.median() works same way , mode()[0]
x.fillna({"Calories" : y},inplace=True)

# Converting to date time
x = pd.read_csv('C:/Users/KC/Downloads/data.csv')
#x["Date"] = pd.to_datetime(x["Date"], format='mixed')
print(x.to_string())
#Removing Rows With NaN Date
#x.dropna(subset=['Date'], inplace = True) 

# Replacing Data
x.loc[7,"Duration"] = 45
for a in x.index:
    if x.loc[a,"Duration"] > 120:
        x.loc[a,"Duration"] = 120 # x.drop[x, inplace = True] for removing row
    else:
        pass
for a in x.index:
    if x.loc[a,"Calories"] > 600:
        x.drop(a, inplace = True)
print(x.duplicated())
x.drop_duplicates(inplace=True)
#Plotting 
x.plot()
plt.show()
x.plot(kind = 'scatter',x = 'Duration',y = 'Calories')
plt.show()
x.plot(kind = 'hist',x = 'Duration',y = 'Calories')
plt.show()
x = pd.read_csv('C:/Users/KC/Downloads/data.csv')
print(x.corr())