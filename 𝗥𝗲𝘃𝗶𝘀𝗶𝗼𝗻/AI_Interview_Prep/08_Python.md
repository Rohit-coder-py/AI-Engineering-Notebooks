# Python

**1. List vs tuple vs set vs dict?**
"A list is ordered and can be changed. A tuple is ordered but can't be changed. A set keeps only unique items. A dictionary stores key-value pairs and gives very fast lookup by key on average."

**2. Mutable vs immutable?**
"Mutable objects can be changed in place, like lists, dicts and sets. Immutable ones can't, like integers, strings and tuples."

**3. Shallow vs deep copy?**
"A shallow copy creates a new outer object, but the nested objects are still shared. A deep copy also copies the nested objects."

**4. What are *args and **kwargs?**
"They let a function accept any number of arguments. *args collects positional ones into a tuple, and **kwargs collects keyword ones into a dictionary."

**5. What is a decorator?**
"It's a function that wraps another function to add behaviour without changing its code, for example logging, timing or authentication."

**6. What is a generator?**
"It's a function that uses yield to give values one at a time. It's memory efficient, so it's useful for large files or streams."

**7. What is a list comprehension?**
"It's a short way to build a list, for example [x*x for x in range(5) if x % 2 == 0]. I avoid it if the logic gets hard to read."

**8. `is` vs `==`?**
"== checks whether the values are equal. is checks whether both names point to the same object. I mostly use is for None."

**9. What is the LEGB rule?**
"It's the order Python searches for a name: Local, Enclosing, Global and then Built-in."

**10. How does exception handling work?**
"I put risky code in try and catch specific errors in except. else runs if there was no error, and finally runs either way."

**11. What is the GIL?**
"In standard CPython, the Global Interpreter Lock lets only one thread run Python bytecode at a time. So for CPU-heavy work I'd use multiprocessing, while threads or async are fine for I/O. Newer Python versions also offer an optional free-threaded build."

**12. What are the four OOP concepts?**
"Encapsulation keeps data and methods together. Inheritance reuses code from a parent class. Polymorphism lets the same method behave differently. Abstraction hides unnecessary detail."

**13. What are lambda, map and filter?**
"A lambda is a small anonymous function. map applies a function to every item, and filter keeps only the items that meet a condition."

**14. NumPy vs Pandas?**
"NumPy is mainly for fast numerical arrays. Pandas is built for labeled, table-like data."

**15. Which Pandas operations do you use most?**
"groupby, merge, fillna, value_counts and pivot_table. I prefer vectorized operations over apply when I can."

**16. __init__ and self? (new)**
"__init__ sets up a new object, and self refers to that particular instance."

**17. Why is a mutable default argument a problem? (new)**
"The default is created only once, so a list can keep old values between calls. I use None as the default and create the list inside."

**18. What is a context manager? (new)**
"It's what we use with the with statement. It handles setup and cleanup, like closing a file even if an error happens."
