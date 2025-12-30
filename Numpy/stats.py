import numpy as np
stats=np.array([[1, 2, 3], [4, 5, 6]])

# min value
print(np.min(stats))

#max value
print(np.max(stats, axis=1))

# sum
print(np.sum(stats ))