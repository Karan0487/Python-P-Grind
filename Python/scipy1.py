import scipy
from scipy import constants
print('Scipy Version: ',scipy.__version__)
print('Cubic Metre Per Liter: ',constants.liter)
print('Pi: ',constants.pi)
print('List of All Constants:',dir(constants))

# Optimizers
# Optimizers are a set of procedures defined in SciPy that either find the minimum value of a function, or the root of an equation.
from scipy.optimize import root
from math import cos

def eqn(x):
  return x + cos(x)

myroot = root(eqn, 0)

print(myroot.x)
    
