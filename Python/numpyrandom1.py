import numpy as np
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns 
x = random.randint(100) 
print(x)
z = random.randint(100,size=(5))
print(z)
y = random.rand(3,5)
print(y)
zrand = random.choice(z)
print (zrand)
zrand2 = random.choice(z,size=(3,5))
print (zrand2)
#setting probability
x = random.choice([3, 5, 7, 9], p=[0.1, 0.3, 0.6, 0.0], size=(3, 5))
print(x)
# permutation
arr = np.array(['A','B','C','D','E'])
random.shuffle(arr) # shuffle changes array positioning
print (arr)
print (random.permutation(arr)) #permutation only shows different

#seaborn module

sns.displot([0, 1, 2, 3, 4, 5])
plt.show()
sns.displot([0,1,2,3,4,5],kind = 'kde')
plt.show()
# Distribution Types
# Gaussian Distribution 
#loc - (Mean) where the peak of the bell exists.
#scale - (Standard Deviation) how flat the graph distribution should be.
#size - The shape of the returned array.
a = random.normal(loc=1,scale = 2,size=(4,4))
print (a)
sns.displot(random.normal(size=1000), kind="kde")
plt.show()
# Binomial Distribution
#n - number of trials.
#p - probability of occurrence of each trial (e.g. for toss of a coin 0.5 each).
#size - The shape of the returned array.
sns.displot(random.binomial(n=10,p=0.5,size=1000))
plt.show()
data = {
"normal": random.normal(loc=50, scale=5, size=1000),
"binomial": random.binomial(n=100, p=0.5, size=1000)
}
sns.displot(data, kind="kde")
plt.show()
#Poisson Distribution
#lam - rate or known number of occurrences e.g. 2 for above problem.
#size - The shape of the returned array.
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns
sns.displot(random.poisson(lam=2, size=1000))
plt.show()
data = {
  "normal": random.normal(loc=50, scale=7, size=1000),
  "poisson": random.poisson(lam=50, size=1000)
}
sns.displot(data, kind="kde")
plt.show()
data = {
  "binomial": random.binomial(n=1000, p=0.01, size=1000),
  "poisson": random.poisson(lam=10, size=1000)
}
sns.displot(data, kind="kde")
plt.show()
#uniform distribution:
#low - lower bound - default 0.0
#high - upper bound - default 1.0
#size - The shape of the returned array
x = random.uniform(size=(2, 3))
print(x)
sns.displot(random.uniform(size=1000), kind="kde")
plt.show()
#logistic distribution
sns.displot(random.logistic(size=1000), kind="kde")
plt.show()
data = {
  "normal": random.normal(scale=2, size=1000),
  "logistic": random.logistic(size=1000)
}

sns.displot(data, kind="kde")

plt.show()
#multinomial distribution
#n - number of times to run the experiment.
#pvals - list of probabilties of outcomes (e.g. [1/6, 1/6, 1/6, 1/6, 1/6, 1/6] for dice roll).
#size - The shape of the returned array.
from numpy import random
x = random.multinomial(n=6, pvals=[1/6, 1/6, 1/6, 1/6, 1/6, 1/6],size = 2)
print(x)
#exponential 
#scale - inverse of rate ( see lam in poisson distribution ) defaults to 1.0.
#size - The shape of the returned array.
sns.displot(random.exponential(size=1000), kind="kde")
plt.show()
#chi square distribution 
#df - degree of freedom
#size - size of returned array
sns.displot(random.chisquare(df=1, size=1000), kind="kde")
plt.show()
#rayleigh distribution
#scale
#size
sns.displot(random.rayleigh(size=1000), kind="kde")
plt.show()
#pareto distribution , i.e 80-20 
#a=shape parameter
#size=shape of returned array
sns.displot(random.pareto(a=2, size=1000))
plt.show()
#zipf distribution 
#Zipf's Law: In a collection, the nth common term is 1/n times of the most common term.
#E.g. the 5th most common word in English occurs nearly 1/5 times as often as the most common word.
#a-distribution parameter
#size-size of returned array
x = random.zipf(a=2, size=1000)
sns.displot(x[x<10])
plt.show()