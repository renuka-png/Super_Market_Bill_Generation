#array
'''
import array 
arr=array.array('i',[1,2,3,4,5])
arr.append(6)
arr.extend([7,8])
print(arr.pop(0))
#for array  in arr:
 #   print(arr)

#multi dimensional array
matrix=[
    [1,2,3],
    [4,5,6]
]
print(matrix[1][2])
#using numpy
import numpy as np
arr=np.array([1,2,3,4])
print(arr[0])


#stack in python
stack=[] 
stack.append(10)
stack.append(20)
stack.append(30)
print(stack)
top=stack.pop()
print(top)
print(stack)
'''

#queue
queue=[]
queue.append(10)
queue.append(20)
queue.append(30)
#first=queue.pop(0)
print(queue)