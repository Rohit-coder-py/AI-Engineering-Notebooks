# Python

**1. List vs tuple vs set vs dict?** List: ordered, mutable. Tuple: ordered, immutable. Set: unique, unordered. Dict: key-value, O(1) lookup.
**2. Mutable vs immutable?** Mutable can change in place (list, dict, set). Immutable cannot (int, str, tuple).
**3. Shallow vs deep copy?** Shallow copies outer object, inner references shared. Deep copies everything recursively.
**4. `*args` and `**kwargs`?** Variable positional args (tuple) and keyword args (dict).
**5. Decorator?** Function that wraps another function to add behavior (logging, timing, auth).
**6. Generator?** Function using `yield`, produces values lazily, memory efficient.
**7. List comprehension?** Compact way to build lists: `[x*x for x in range(5) if x%2==0]`.
**8. `is` vs `==`?** `==` compares values, `is` compares identity (same object).
**9. LEGB rule?** Scope lookup order: Local, Enclosing, Global, Built-in.
**10. Exception handling?** try/except/else/finally; raise custom exceptions.
**11. GIL?** CPython lock allowing one thread to execute Python bytecode at a time; use multiprocessing for CPU-bound work.
**12. OOP pillars?** Encapsulation, inheritance, polymorphism, abstraction.
**13. Lambda, map, filter?** Anonymous function; map applies function to each item; filter keeps items passing a condition.
**14. NumPy vs Pandas?** NumPy: fast numeric arrays. Pandas: tabular data (DataFrame) with labels.
**15. Common Pandas ops?** `groupby`, `merge`, `apply`, `fillna`, `pivot_table`, `value_counts`.
