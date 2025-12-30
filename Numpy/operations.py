import numpy as np
a=np.array([[1, 2, 3, 4, 5, 6, 7], 
        [8, 9, 10, 11, 12, 13, 14]])
print(a)    

# get a specific element [row, column]
print(a[0, 5])

# get a specific row
print (a[0, : ])
           
# get a specific column
print(a[: ,2])

# [startindex:endindex:step]
print(a[0, 1 : 6 : 2])

# updating elements
a[1, 5] = 20
a[: ,2] = [1, 2]
print(a)

