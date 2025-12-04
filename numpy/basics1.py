 
import numpy as np
arr=np.zeros((3,4), dtype=int)
print("Logic-1\n",arr)
data=np.full((3,4),0)
print("Logic-2\n",data)
zero=np.array(([[0]*4]*3))
print("Logic-3 \n",zero)

import numpy as np
A = np.array([10, 20, 30, 40, 50])
B = np.array([25, 35, 67, 89, 66])
print("Addition:\n", A + B)
print("Subtraction (A - B):\n", A - B)
print("Multiplication:\n", A * B)
print("Division (A / B):\n", A / B)
print("Square of A:\n", A**2)
print("Square of B:\n", B**2)
print("Square Root of A:\n", np.sqrt(A))
print("Square Root of B:\n", np.sqrt(B))
print("Exponential of A:\n", np.exp(A))
print("Exponential of B:\n", np.exp(B))
print("Sign change of A:\n", -A)
print("Sign change of B:\n", -B)






import numpy as np
arr=np.array([10,20,30,40,50,20])
print("sum\n",np.sum(arr))
print("mean\n",np.mean(arr))
print("median\n",np.median(arr))
print("standard deviation\n",np.std(arr))
print("variance\n",np.var(arr))




