import numpy as np
a=np.ones((2,3))
b=np.full((3, 2), 2)
print(a)
print(b)

print(np.matmul(a, b))

#finding detetminants
c=np.identity(3)
print(np.linalg.det(c))