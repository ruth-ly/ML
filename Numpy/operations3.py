import numpy as np

# Mathematics
a=np.array([1, 2, 3, 4])
print(a)

print(a+2)
print(a-2)
print(a*2)
print(a/2)

# matrices operations
b=np.array([1, 0, 1, 0])
print(a+b)

print(np.sin(a))

# print 1 to 30 in 6 rows and 5 columns

a=np.arange(1, 31).reshape(6, 5)
print(a)