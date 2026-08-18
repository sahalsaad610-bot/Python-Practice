import numpy as np
a = [[40,20,50,10],[90,60,45,20]]
b = np.sort(a)
c = np.sort(a,axis = 0)
d = np.argsort(a,axis = 0)
e = np.sort(a)[::-1]
print(b)
print(c)
print(d)
print(e)
