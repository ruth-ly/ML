# data can be stored in form of arrays.. lists are slow and numpy is fast because numpy uses 
# types.. numpy uses less number of bytes so faster to read than lists..
# no type checking when checking through objects

import numpy as np 

a=np.array([1, 2, 3])
print(a)
print(a.ndim) #dimension of array
print(a.shape) #(rows,columns)
print(a.dtype)# data type
b=np.array([[4.0 , 5.0 , 6.0 ], [7.0, 8.0, 9.0]])
print(b)
print(b.ndim)
print(b.shape)
print(b.dtype)