import numpy as np


def divider():
    print("*" * 35)
    print(" ")
    
    
a = [1, 2, 3]
b = np.array([1, 2, 3])
print(a * 2)   # [1, 2, 3, 1, 2, 3]
print(b * 2)   # [2 4 6]



# How do you create a NumPy array?

np.array([1, 2, 3])            # from list
np.array([[1, 2], [3, 4]])     # 2D
np.zeros((2, 3))               # all zeros
np.ones((2, 3))                # all ones
np.arange(0, 10, 2)            # [0 2 4 6 8]
l = np.linspace(0, 1, 5)           # 5 equally spaced numbers
ra = np.random.rand(6, 3)           # random numbers


print(l)
print(ra)


a = np.array([1, 2, 3])
b = np.array(a)     # new copy
c = np.asarray(a)   # same object, no copy
print(c is a)       # True
print(b is a)       # False
# Use asarray when you only want to make sure something is an array without wasting memory.




arr = np.array([[1, 2, 3], [4, 5, 6]])
arr.shape   # (2, 3)  -> 2 rows, 3 columns
arr.size    # 6       -> total elements
arr.ndim    # 2       -> number of dimensions
arr.dtype   # int64   -> data type of elements


#Boolean indexing

a = np.array([5, 12, 8, 20])
mask = a > 10          # [False True False True]
print(a[mask])             # [12 20]


#Fancy Indexing
a = np.array([10, 20, 30, 40, 50])
print(a[[0, 2, 4]] )     # [10 30 50]
print(a[[4, 0]])         # [50 10]


#fiter
divider()

a = np.array([1, 5, 10, 15, 20])
print(a[a > 8])                       # [10 15 20]
print(a[(a > 5) & (a < 20)])          # [10 15]   -> use & and | with brackets
print(a[(a < 5) | (a > 15)])          # [1 20]



a = np.array([10, 20, 30, 40])

print((a > 15) | (a < 15))
divider()

#arange vs linspace

a = np.arange(1, 11)

print(a)



b = np.linspace(1, 10,5)

print(b)


divider()

#view vs copy


a = np.array([1, 2, 3, 4])
v = a[1:3]         # slicing -> view
v[0] = 99
print(a)           # [ 1 99  3  4]  original changed!

c = a.copy()       # explicit copy
c[0] = 0
print(a)           # original not affected