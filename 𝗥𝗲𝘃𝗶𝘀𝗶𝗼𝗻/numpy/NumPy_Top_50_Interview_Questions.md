# NumPy – Top 50 Interview Questions (with Answers)

**For:** AI Intern / ML Intern / Data Science Intern / Data Analyst roles (fresher level)

**How to use this file:**
- Har answer me pehle **short answer** hai (jo tum interview me seedha bol sakte ho), phir **example/code**.
- Interview me answer 3 steps me do: **Definition → Difference/Why → Small example.**
- Code khud type karke run karo. Sirf padhne se yaad nahi rehta.

```python
import numpy as np
```

---

## 1. Fundamentals (8)

### 1. What is NumPy and why do we use it?
**NumPy (Numerical Python)** is a Python library for fast numerical computing. It provides the **ndarray** (n-dimensional array) and many functions for math, statistics, linear algebra and random numbers.

We use it because it is **much faster** and uses **less memory** than Python lists, and almost every data science library (Pandas, Scikit-learn, TensorFlow, PyTorch) is built on top of it.

---

### 2. Difference between Python lists and NumPy arrays?

| Feature | Python List | NumPy Array |
|---|---|---|
| Data type | Can hold mixed types | Holds **one data type** (homogeneous) |
| Speed | Slower | Much faster (C implementation) |
| Memory | More | Less (contiguous memory) |
| Math operations | `[1,2]+[3,4]` gives `[1,2,3,4]` (joins) | `arr1 + arr2` does **element-wise** addition |
| Vectorized ops | No (need loops) | Yes |

```python
a = [1, 2, 3]
b = np.array([1, 2, 3])
print(a * 2)   # [1, 2, 3, 1, 2, 3]
print(b * 2)   # [2 4 6]
```

---

### 3. What is an ndarray?
`ndarray` is the **core object of NumPy**: a fixed-size, homogeneous, n-dimensional array. It has attributes like `shape`, `ndim`, `size`, `dtype`. It can be 1-D (vector), 2-D (matrix), 3-D or more.

---

### 4. What are the advantages of NumPy?
- **Fast** (vectorized operations, written in C)
- **Memory efficient**
- **Broadcasting** (operate on different shapes)
- Large collection of **mathematical functions**
- Easy **indexing and slicing**
- Base for Pandas, Scikit-learn, Matplotlib, PyTorch etc.

---

### 5. How do you create a NumPy array?
```python
np.array([1, 2, 3])            # from list
np.array([[1, 2], [3, 4]])     # 2D
np.zeros((2, 3))               # all zeros
np.ones((2, 3))                # all ones
np.arange(0, 10, 2)            # [0 2 4 6 8]
np.linspace(0, 1, 5)           # 5 equally spaced numbers
np.random.rand(3, 3)           # random numbers
```

---

### 6. Difference between `np.array()` and `np.asarray()`?
- `np.array()` **creates a copy** of the data by default.
- `np.asarray()` **does not copy** if the input is already an ndarray (of the same dtype). It returns the same object.

```python
a = np.array([1, 2, 3])
b = np.array(a)     # new copy
c = np.asarray(a)   # same object, no copy
print(c is a)       # True
print(b is a)       # False
```
**Use asarray** when you only want to make sure something is an array without wasting memory.

---

### 7. Difference between `np.arange()` and `np.linspace()`?

| `arange(start, stop, step)` | `linspace(start, stop, num)` |
|---|---|
| You give the **step size** | You give the **number of points** |
| `stop` is **excluded** | `stop` is **included** (by default) |
| Float steps can give unexpected length | Safer for floats |

```python
np.arange(0, 1, 0.25)    # [0.   0.25 0.5  0.75]
np.linspace(0, 1, 5)     # [0.   0.25 0.5  0.75 1.  ]
```

---

### 8. What are `zeros()`, `ones()`, `empty()` and `eye()`?
- `np.zeros((2,3))` → array filled with 0
- `np.ones((2,3))` → array filled with 1
- `np.empty((2,3))` → array **without initializing** values (contains random leftover memory values, fastest)
- `np.eye(3)` → **identity matrix** (1 on the diagonal, 0 elsewhere)

```python
np.eye(3)
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]]
```
**Tip:** `empty()` does not mean "empty array". It means "uninitialized".

---

## 2. Array Attributes & Indexing (8)

### 9. Explain `shape`, `size`, `ndim` and `dtype`.
```python
arr = np.array([[1, 2, 3], [4, 5, 6]])
arr.shape   # (2, 3)  -> 2 rows, 3 columns
arr.size    # 6       -> total elements
arr.ndim    # 2       -> number of dimensions
arr.dtype   # int64   -> data type of elements
```

---

### 10. What is indexing and slicing?
- **Indexing** = accessing a **single element** using its position (starts from 0).
- **Slicing** = accessing a **range** of elements using `start:stop:step` (stop excluded).

```python
a = np.array([10, 20, 30, 40, 50])
a[2]       # 30
a[1:4]     # [20 30 40]
a[::2]     # [10 30 50]
```

---

### 11. How do you access a particular row and column?
```python
m = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])
m[1]        # row 1      -> [4 5 6]
m[:, 2]     # column 2   -> [3 6 9]
m[1, 2]     # element    -> 6
m[0:2, 1:3] # sub-matrix -> [[2 3] [5 6]]
```

---

### 12. What is negative indexing?
Counting from the **end**. `-1` is the last element, `-2` is the second last.
```python
a = np.array([10, 20, 30, 40])
a[-1]     # 40
a[-2]     # 30
a[::-1]   # [40 30 20 10] (reverse)
```

---

### 13. What is Boolean indexing?
Using a **True/False array (mask)** to select elements.
```python
a = np.array([5, 12, 8, 20])
mask = a > 10          # [False True False True]
a[mask]                # [12 20]
```

---

### 14. What is fancy indexing?
Using a **list or array of indices** to pick elements in any order.
```python
a = np.array([10, 20, 30, 40, 50])
a[[0, 2, 4]]      # [10 30 50]
a[[4, 0]]         # [50 10]
```
**Important:** Fancy indexing **always returns a copy**, not a view.

---

### 15. How do you filter values based on conditions?
```python
a = np.array([1, 5, 10, 15, 20])
a[a > 8]                       # [10 15 20]
a[(a > 5) & (a < 20)]          # [10 15]   -> use & and | with brackets
a[(a < 5) | (a > 15)]          # [1 20]
```
**Common mistake:** using `and` / `or` instead of `&` / `|` gives an error.

---

### 16. Difference between a view and a copy?
- **View:** a new array object that **shares the same data** with the original. Changing one changes the other.
- **Copy:** a **separate** array with its own data. Changes do not affect the original.

```python
a = np.array([1, 2, 3, 4])
v = a[1:3]         # slicing -> view
v[0] = 99
print(a)           # [ 1 99  3  4]  original changed!

c = a.copy()       # explicit copy
c[0] = 0
print(a)           # original not affected
```
- Slicing, `reshape()` (usually), `ravel()` (usually) → **view**
- Fancy indexing, Boolean indexing, `flatten()`, `.copy()` → **copy**
- Check with `np.shares_memory(a, b)` or `b.base is a`.

---

## 3. Array Manipulation (7)

### 17. What is reshaping?
Changing the **shape** of an array without changing its data. Total number of elements must stay the same.
```python
a = np.arange(6)          # [0 1 2 3 4 5]
a.reshape(2, 3)           # 2 rows, 3 cols
a.reshape(3, -1)          # -1 = NumPy calculates it automatically -> (3, 2)
```

---

### 18. Difference between `reshape()` and `resize()`?

| `reshape()` | `resize()` |
|---|---|
| Returns a new shaped array (usually a view) | Changes the array (as method: **in place**) |
| Total elements must match, otherwise **error** | Total elements can differ; extra space is **filled/trimmed** |

```python
a = np.arange(4)
np.resize(a, (2, 3))   # [[0 1 2] [3 0 1]]  -> repeats data to fill
```
`np.resize()` (function) repeats the data to fill the new size. `a.resize()` (method) pads with zeros and works in-place.

---

### 19. Difference between `flatten()` and `ravel()`?
Both convert a multi-dimensional array into **1-D**.

| `flatten()` | `ravel()` |
|---|---|
| Always returns a **copy** | Returns a **view** whenever possible |
| Safer, slower | Faster, less memory |

```python
m = np.array([[1, 2], [3, 4]])
m.flatten()   # [1 2 3 4]
m.ravel()     # [1 2 3 4]
```

---

### 20. What is transposing?
Flipping rows and columns. Shape `(m, n)` becomes `(n, m)`.
```python
m = np.array([[1, 2, 3], [4, 5, 6]])   # (2, 3)
m.T                                     # (3, 2)
np.transpose(m)                         # same
```

---

### 21. Difference between `concatenate()` and `stack()`?
- `np.concatenate()` joins arrays along an **existing axis** (number of dimensions stays the same).
- `np.stack()` joins arrays along a **new axis** (dimension increases by 1).

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
np.concatenate([a, b])   # [1 2 3 4 5 6]       shape (6,)
np.stack([a, b])         # [[1 2 3] [4 5 6]]   shape (2, 3)
```

---

### 22. Difference between `vstack()` and `hstack()`?
- `vstack` = **vertical** stacking (adds as new rows)
- `hstack` = **horizontal** stacking (adds as new columns)

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
np.vstack([a, b])   # [[1 2 3] [4 5 6]]   shape (2, 3)
np.hstack([a, b])   # [1 2 3 4 5 6]       shape (6,)
```

---

### 23. What are `squeeze()` and `expand_dims()`?
- `squeeze()` **removes** dimensions of size 1.
- `expand_dims()` **adds** a new dimension of size 1.

```python
a = np.array([[[1, 2, 3]]])       # shape (1, 1, 3)
np.squeeze(a).shape               # (3,)

b = np.array([1, 2, 3])           # shape (3,)
np.expand_dims(b, axis=0).shape   # (1, 3)  -> row vector
np.expand_dims(b, axis=1).shape   # (3, 1)  -> column vector
```
Useful in ML when a model needs a batch dimension, e.g. shape `(1, 28, 28)`.

---

## 4. Mathematical & Statistical Operations (7)

### 24. How do you calculate mean, median and mode?
```python
a = np.array([1, 2, 2, 3, 4])
np.mean(a)      # 2.4
np.median(a)    # 2.0

# NumPy has NO direct mode function. Options:
vals, counts = np.unique(a, return_counts=True)
vals[np.argmax(counts)]      # 2  (mode)

# or use SciPy
from scipy import stats
stats.mode(a)
```
**Tip:** Saying "NumPy has no built-in mode" is a good point to mention in an interview.

---

### 25. Difference between variance and standard deviation?
- **Variance** = average of squared differences from the mean. Unit is **squared** (e.g. cm²).
- **Standard deviation** = **square root** of variance. Same unit as data.

```python
a = np.array([2, 4, 4, 4, 5, 5, 7, 9])
np.var(a)   # 4.0
np.std(a)   # 2.0
```
**Follow-up:** `np.var(a, ddof=1)` gives **sample** variance (divides by n-1). Default `ddof=0` is **population**.

---

### 26. How do you calculate minimum and maximum?
```python
a = np.array([4, 9, 1, 7])
np.min(a)    # 1      (or a.min())
np.max(a)    # 9      (or a.max())
```
For 2-D arrays you can use `axis`: `m.max(axis=0)` gives the max of each column.

---

### 27. Difference between `min()` and `argmin()`?
- `min()` returns the **smallest value**.
- `argmin()` returns the **index** of the smallest value.

```python
a = np.array([4, 9, 1, 7])
a.min()      # 1
a.argmin()   # 2
```
Same for `max()` and `argmax()`.

---

### 28. What is `axis` in NumPy?
`axis` tells NumPy **along which direction** to apply the operation.
- `axis=0` → operation goes **down the rows** → result **per column**
- `axis=1` → operation goes **across the columns** → result **per row**

```python
m = np.array([[1, 2, 3],
              [4, 5, 6]])
m.sum(axis=0)   # [5 7 9]   -> column sums
m.sum(axis=1)   # [ 6 15]   -> row sums
m.sum()         # 21        -> everything
```
**Memory trick:** The axis you mention is the one that **disappears** from the shape. `(2,3)` with `axis=0` → `(3,)`.

---

### 29. Difference between `sum()` and `cumsum()`?
- `sum()` gives **one total**.
- `cumsum()` gives the **running (cumulative) total** at each position.

```python
a = np.array([1, 2, 3, 4])
a.sum()      # 10
a.cumsum()   # [ 1  3  6 10]
```

---

### 30. What is `np.where()`?
It has two uses:

**1) Find indices where a condition is True**
```python
a = np.array([5, 12, 8, 20])
np.where(a > 10)         # (array([1, 3]),)
```

**2) Conditional replacement (like if-else for arrays)**
```python
np.where(a > 10, "high", "low")    # ['low' 'high' 'low' 'high']
np.where(a < 0, 0, a)              # replace negatives with 0
```

---

## 5. Broadcasting & Vectorization (6)

### 31. What is broadcasting?
Broadcasting is how NumPy performs operations on arrays of **different shapes** by automatically "stretching" the smaller array to match the bigger one, **without actually copying data**.

```python
a = np.array([[1, 2, 3],
              [4, 5, 6]])     # (2, 3)
b = np.array([10, 20, 30])    # (3,)
a + b
# [[11 22 33]
#  [14 25 36]]
```
Even a scalar works: `a + 5` broadcasts 5 to every element.

---

### 32. What are the rules of broadcasting?
Compare shapes **from right to left**. Two dimensions are compatible if:
1. They are **equal**, or
2. One of them is **1**.

If the arrays have different number of dimensions, the smaller shape is padded with **1s on the left**.

| Shape A | Shape B | Result |
|---|---|---|
| (3, 4) | (4,) | works → (3, 4) |
| (3, 1) | (1, 4) | works → (3, 4) |
| (3, 4) | (3,) | **error** (4 vs 3) |

---

### 33. What is vectorization?
Performing operations on the **whole array at once** without writing explicit Python `for` loops. The loop runs internally in fast C code.

```python
# Loop (slow)
result = []
for x in a:
    result.append(x * 2)

# Vectorized (fast)
result = a * 2
```

---

### 34. Why is NumPy faster than Python loops?
1. **Written in C** (compiled), no Python interpreter overhead per element.
2. **Contiguous memory** and fixed data type → better CPU cache usage.
3. **Vectorization**: one function call handles all elements.
4. Uses optimized libraries (BLAS/LAPACK) and SIMD instructions.
5. No type checking on every element (homogeneous data).

---

### 35. What is the difference between broadcasting and vectorization?
- **Vectorization** = applying an operation on the **entire array without loops**.
- **Broadcasting** = a **rule** that allows operations between arrays of **different shapes**.

They work together: `a + b` is vectorized, and if shapes differ, broadcasting makes it possible.

---

### 36. What happens when two arrays have incompatible shapes?
NumPy raises a **ValueError**:
```python
a = np.ones((3, 4))
b = np.ones((3,))
a + b
# ValueError: operands could not be broadcast together with shapes (3,4) (3,)
```
**Fix:** reshape or add an axis, e.g. `a + b[:, np.newaxis]` (makes `b` shape `(3, 1)`).

---

## 6. Linear Algebra (5)

### 37. Difference between `*` and `@`?
- `*` = **element-wise** multiplication.
- `@` = **matrix multiplication** (dot product of rows and columns).

```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
A * B    # [[ 5 12] [21 32]]
A @ B    # [[19 22] [43 50]]
```

---

### 38. Difference between `np.dot()` and `np.matmul()`?
For **1-D and 2-D arrays**, both give the same result. Differences:

| `np.dot()` | `np.matmul()` / `@` |
|---|---|
| Allows scalar multiplication | **Does not allow** scalars |
| For N-D arrays: sum-product over last axis of A and second-last of B | For N-D arrays: treats them as **stacks of matrices** and broadcasts |

For modern code, prefer `@` (matmul) for matrix multiplication.

---

### 39. How do you calculate the transpose of a matrix?
```python
A = np.array([[1, 2, 3], [4, 5, 6]])
A.T
np.transpose(A)
```

---

### 40. How do you calculate the determinant and inverse of a matrix?
```python
A = np.array([[1, 2], [3, 4]])
np.linalg.det(A)    # -2.0
np.linalg.inv(A)    # inverse matrix
```
- Matrix must be **square**.
- Inverse exists only if **determinant ≠ 0** (non-singular). Otherwise → `LinAlgError`.

---

### 41. What is the difference between `np.linalg.inv()` and `np.linalg.solve()`?
To solve the equation **Ax = b**:
- With inverse: `x = np.linalg.inv(A) @ b`
- Directly: `x = np.linalg.solve(A, b)`

**`solve()` is preferred** because it is **faster**, **more numerically stable/accurate**, and doesn't compute the full inverse.

```python
A = np.array([[2, 1], [1, 3]])
b = np.array([8, 13])
np.linalg.solve(A, b)   # [2.2 3.6]
```

---

## 7. Missing Values & Random Numbers (4)

### 42. What is NaN?
**NaN = Not a Number.** It represents **missing or undefined** values (e.g. `0/0`). It is of type float.

```python
a = np.array([1, 2, np.nan, 4])
np.isnan(a)         # [False False True False]
np.nan == np.nan    # False (!) -> always use np.isnan()
```

---

### 43. Difference between `np.mean()` and `np.nanmean()`?
- `np.mean()` returns **NaN** if any value is NaN.
- `np.nanmean()` **ignores NaN** values.

```python
a = np.array([1, 2, np.nan, 4])
np.mean(a)      # nan
np.nanmean(a)   # 2.333...
```
Similarly: `nansum`, `nanmax`, `nanmin`, `nanstd`.

---

### 44. How do you generate random numbers using NumPy?
```python
np.random.rand(3)                  # uniform [0, 1)
np.random.randn(3)                 # standard normal (mean 0, std 1)
np.random.randint(1, 10, size=5)   # random integers 1 to 9
np.random.choice([1, 2, 3], size=2)  # random pick from list

# Modern recommended way
rng = np.random.default_rng(42)
rng.random(3)
rng.integers(1, 10, size=5)
```

---

### 45. What is the purpose of `np.random.seed()`?
It sets the **starting point of the random number generator** so you get the **same random numbers every time**. This gives **reproducibility**, which is important for experiments, train/test splits and debugging.

```python
np.random.seed(42)
print(np.random.rand(2))   # always gives the same numbers
```

---

## 8. Practical Coding (5)

### 46. Find the second-largest element in a NumPy array.
```python
a = np.array([10, 50, 30, 50, 20])

# Method 1: unique (sorted, duplicates removed)
second = np.unique(a)[-2]
print(second)      # 30

# Method 2: sort
print(np.sort(a)[-2])   # 50 (wrong if duplicates exist!)
```
**Tip:** Mention duplicates. `np.unique()` handles them correctly.

---

### 47. Find duplicate elements in an array.
```python
a = np.array([1, 2, 3, 2, 4, 3, 5])

vals, counts = np.unique(a, return_counts=True)
duplicates = vals[counts > 1]
print(duplicates)    # [2 3]
```

---

### 48. Replace all negative values with zero.
```python
a = np.array([3, -1, 5, -7, 2])

# Method 1: Boolean indexing
a[a < 0] = 0

# Method 2: np.where
b = np.where(a < 0, 0, a)

# Method 3: np.clip
c = np.clip(a, 0, None)
```

---

### 49. Normalize an array using Min-Max normalization.
**Formula:** `x_norm = (x - min) / (max - min)` → scales values to the range **0 to 1**.

```python
a = np.array([10, 20, 30, 40, 50])
norm = (a - a.min()) / (a.max() - a.min())
print(norm)    # [0.   0.25 0.5  0.75 1.  ]
```
**Follow-up:** Z-score standardization: `(a - a.mean()) / a.std()`.

---

### 50. Calculate the sum of each row and each column of a matrix.
```python
m = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

row_sum = m.sum(axis=1)   # [ 6 15 24]
col_sum = m.sum(axis=0)   # [12 15 18]
```

---

# Bonus Section

## A. Quick Cheat Sheet

| Task | Code |
|---|---|
| Create array | `np.array([1,2,3])` |
| Shape / size / ndim / dtype | `a.shape`, `a.size`, `a.ndim`, `a.dtype` |
| Reshape | `a.reshape(2,3)` |
| Flatten to 1-D | `a.ravel()` / `a.flatten()` |
| Row / column sum | `a.sum(axis=1)` / `a.sum(axis=0)` |
| Condition filter | `a[a > 5]` |
| Conditional replace | `np.where(a < 0, 0, a)` |
| Unique values | `np.unique(a)` |
| Sort | `np.sort(a)` |
| Matrix multiply | `A @ B` |
| Ignore NaN | `np.nanmean(a)` |
| Reproducible random | `np.random.seed(42)` |

## B. Common Follow-up Questions Interviewers Ask

1. **What is the default dtype of a NumPy array?** → `int64` for integers, `float64` for floats (platform dependent).
2. **How to change dtype?** → `a.astype(float)`.
3. **What is `np.newaxis`?** → Alias for `None`, used to add a dimension.
4. **How to sort an array?** → `np.sort(a)`; for indices use `np.argsort(a)`.
5. **How to find unique values?** → `np.unique(a)`.
6. **How to check if an array has NaN?** → `np.isnan(a).any()`.
7. **How to convert NumPy array to list?** → `a.tolist()`.
8. **Difference between `np.sort()` and `a.sort()`?** → `np.sort()` returns a sorted copy; `a.sort()` sorts in place.
9. **How to save/load arrays?** → `np.save("a.npy", a)` / `np.load("a.npy")`.
10. **Difference between NumPy and Pandas?** → NumPy: homogeneous numeric arrays, faster for math. Pandas: labeled tabular data (DataFrame), mixed types, built on NumPy.

## C. Tips for Your First Interview (Fresher / Intern)

- **Pehle chhota answer do**, phir example. Lamba bolne se confuse ho jaoge.
- Agar answer nahi aata, bolo: *"I'm not sure about this, but my understanding is..."* Bluff mat karo. Honesty achi lagti hai.
- **Apne projects NumPy se connect karo.** Example: "In my Cats vs Dogs / Fraud Detection project I used NumPy for array handling, normalization and reshaping data before passing it to the PyTorch model."
- Coding question aaye to **pehle bolo ki tum kya approach lene wale ho**, phir likho.
- Edge cases mention karo: duplicates, empty array, NaN values, negative numbers.
- Interview se pehle ye 10 cheezein hand pe practice karo: **broadcasting, axis, view vs copy, reshape/flatten/ravel, Boolean indexing, np.where, vstack/hstack, `*` vs `@`, nanmean, seed.** Yehi sabse zyada puchi jaati hain.
- "Why NumPy is faster than lists?" aur "view vs copy" almost har interview me aate hain.

## D. 5 Extra Practice Questions

1. Create a 5x5 matrix with 1s on the border and 0s inside.
2. Swap two rows of a matrix.
3. Find the indices of the top 3 largest values in an array.
4. Count how many elements are greater than the mean.
5. Create a checkerboard pattern (8x8 matrix of 0 and 1).

**Hints:**
```python
# 1
m = np.ones((5, 5)); m[1:-1, 1:-1] = 0
# 2
m[[0, 1]] = m[[1, 0]]
# 3
np.argsort(a)[-3:][::-1]
# 4
(a > a.mean()).sum()
# 5
c = np.zeros((8, 8), dtype=int); c[1::2, ::2] = 1; c[::2, 1::2] = 1
```

---

**Best of luck for your first interview! 🚀 Confidence rakho, basics clear hain to sab ho jayega.**
