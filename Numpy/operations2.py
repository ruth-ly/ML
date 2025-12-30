import numpy as np
# All zero matrix
print(np.zeros(5))
print(np.zeros((2, 3, 2)))

# All ones matrix
print(np.ones((4, 2, 2)))

# Any other number
print(np.full((2, 2), 99))

# Random decimal number
print(np.random.rand(4, 2))

# Random integer values
print(np.random.randint(7, size=(3, 3))) # 7 is maximum integer it can't be 7

# Identity matrix
print(np.identity(3))

# Copying caution
a=np.array([1, 2, 3])
b=a.copy()
b[0]=100
print(a)
print(b)