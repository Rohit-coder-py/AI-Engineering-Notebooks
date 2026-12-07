# Pandas – Top 50 Interview Questions (with Answers)

**For:** AI Intern / ML Intern / Data Science Intern / Data Analyst roles (fresher level)

**How to use this file:**
- Har answer me pehle **short answer** hai (jo tum interview me seedha bol sakte ho), phir **example/code**.
- Interview me answer 3 steps me do: **Definition → Difference/Why → Small example.**
- Code khud type karke run karo. Sirf padhne se yaad nahi rehta.

```python
import pandas as pd
import numpy as np
```

**Version note:** Kuch purane methods naye versions me change hue hain (e.g. `applymap` → `DataFrame.map`, `fillna(method="ffill")` → `.ffill()`, resample alias `"M"` → `"ME"`). Interview me naya style use karo, purana bhi pehchano.

---

## 1. Fundamentals (7)

### 1. What is Pandas and why do we use it?
**Pandas** is a Python library for **data manipulation and analysis**. It gives two main data structures: **Series** (1-D) and **DataFrame** (2-D table with labeled rows and columns).

We use it to **load, clean, transform, filter, group, merge and analyze** tabular data (CSV, Excel, SQL, JSON). It is built on top of NumPy and is used before almost every ML model to prepare data.

---

### 2. What is the difference between a Series and a DataFrame?

| Series | DataFrame |
|---|---|
| **1-D** labeled array | **2-D** labeled table (rows + columns) |
| One column of data | Collection of Series (each column is a Series) |
| Has one `dtype` | Each column can have a **different dtype** |

```python
s = pd.Series([10, 20, 30], index=["a", "b", "c"])
df = pd.DataFrame({"name": ["Amit", "Riya"], "age": [25, 30]})
type(df["age"])    # pandas.core.series.Series
```

---

### 3. Difference between NumPy and Pandas?

| NumPy | Pandas |
|---|---|
| Homogeneous **n-dimensional arrays** | **Labeled** tabular data (Series / DataFrame) |
| Access by **position** | Access by **label or position** |
| Best for fast numerical math | Best for data cleaning, grouping, merging, missing values |
| No built-in missing value handling | Built-in `NaN` handling, `dropna`, `fillna` |

Pandas is **built on NumPy**. Each column of a DataFrame is internally backed by a NumPy array (or similar).

---

### 4. How do you create a DataFrame?
```python
# From dictionary (keys = columns)
df = pd.DataFrame({"name": ["Amit", "Riya"], "age": [25, 30]})

# From list of lists
df = pd.DataFrame([["Amit", 25], ["Riya", 30]], columns=["name", "age"])

# From list of dictionaries (each dict = one row)
df = pd.DataFrame([{"name": "Amit", "age": 25}, {"name": "Riya", "age": 30}])

# From NumPy array
df = pd.DataFrame(np.random.rand(3, 2), columns=["a", "b"])

# From file
df = pd.read_csv("data.csv")
```

---

### 5. What is an Index in Pandas?
The **index** is the **label for each row** (default: 0, 1, 2, ...). It allows fast lookup, alignment of data during operations, and joins.

```python
s1 = pd.Series([1, 2], index=["a", "b"])
s2 = pd.Series([10, 20], index=["b", "c"])
s1 + s2
# a     NaN
# b    12.0
# c     NaN     -> data is aligned by INDEX, not position
```
**Key point:** Pandas **aligns on index labels** during arithmetic. Non-matching labels give `NaN`.

---

### 6. How do you read and write files in Pandas?
```python
df = pd.read_csv("data.csv")
df = pd.read_excel("data.xlsx", sheet_name="Sheet1")   # needs openpyxl
df = pd.read_json("data.json")

df.to_csv("clean.csv", index=False)    # index=False -> don't save index column
df.to_excel("clean.xlsx", index=False)
```
**Useful `read_csv` parameters:**
```python
pd.read_csv(
    "data.csv",
    usecols=["name", "salary", "join_date"],  # load only needed columns
    nrows=1000,                                # first 1000 rows only
    parse_dates=["join_date"],                 # convert to datetime
    na_values=["NA", "?", "-"],                # treat these as NaN
    dtype={"name": "string"},                  # force dtypes
    sep=";", encoding="utf-8"
)
```

---

### 7. How do you quickly inspect a DataFrame?
```python
df.head()          # first 5 rows
df.tail(3)         # last 3 rows
df.shape           # (rows, columns)
df.columns         # column names
df.dtypes          # data type of each column
df.info()          # dtypes + non-null counts + memory (shows missing values!)
df.describe()      # count, mean, std, min, quartiles, max (numeric columns)
df.describe(include="object")   # for text columns
df.nunique()       # unique values per column
df.sample(5)       # random 5 rows
```
**Tip:** First 3 commands on any new dataset: `df.head()`, `df.info()`, `df.describe()`.

---

## 2. Selection & Indexing (8)

### 8. What is the difference between `loc` and `iloc`?

| `loc` | `iloc` |
|---|---|
| **Label-based** | **Position-based** (integer) |
| Slice end is **included** | Slice end is **excluded** |

```python
df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]}, index=["x", "y", "z"])

df.loc["x":"y", "a"]    # rows x AND y (both included) -> [1, 2]
df.iloc[0:2, 0]         # rows 0, 1 (2 excluded)       -> [1, 2]
df.loc["z", "b"]        # 6
df.iloc[-1, 1]          # 6
```
**Common mistake:** After filtering, the index has gaps (e.g. 0, 3, 7). `iloc[1]` = 2nd row, `loc[1]` = row **labeled** 1 (may not exist).

---

### 9. How do you select one or multiple columns? (`df["a"]` vs `df[["a"]]`)
```python
df["age"]            # Series (single brackets)
df[["age"]]          # DataFrame with one column (double brackets)
df[["name", "age"]]  # multiple columns -> DataFrame
df.age               # attribute style (works only if name has no spaces / clashes)
```
**Why double brackets?** The outer `[]` is the selection, the inner `[]` is a **list** of column names.

---

### 10. How do you filter rows using conditions?
```python
df[df["age"] > 25]
df[(df["age"] > 25) & (df["dept"] == "IT")]      # AND
df[(df["dept"] == "HR") | (df["salary"] > 40000)] # OR
df[~(df["dept"] == "HR")]                         # NOT
```
**Common mistake:** Using `and` / `or` instead of `&` / `|`, or forgetting **brackets** around each condition → error.

---

### 11. What are `isin()`, `between()`, `query()` and `str.contains()`?
```python
df[df["dept"].isin(["HR", "IT"])]            # value in a list
df[df["age"].between(25, 30)]                # inclusive on both ends
df.query("age > 25 and dept == 'IT'")        # SQL-like readable filter
df[df["name"].str.contains("a", case=False)] # text search
df[df["name"].str.startswith("A")]
```

---

### 12. What are `set_index()` and `reset_index()`?
- `set_index("col")` → makes a column the **index**.
- `reset_index()` → moves the index back to a **column** and creates a fresh 0..n-1 index.

```python
df2 = df.set_index("name")
df2.loc["Amit"]               # access row by name

df2.reset_index()             # index becomes a column again
df.reset_index(drop=True)     # throw away old index (common after filtering/sorting)
```

---

### 13. How do you select rows by condition AND specific columns at the same time?
Use **`loc`** with a condition for rows and a list for columns:
```python
df.loc[df["age"] > 25, ["name", "salary"]]
df.loc[df["dept"] == "IT", "salary"]            # one column -> Series
```
For a **single value** (fast): `df.at[row_label, "col"]` and `df.iat[row_pos, col_pos]`.

---

### 14. What is `SettingWithCopyWarning` and how do you avoid it?
It appears when you try to modify a **slice that may be a copy** of the original (**chained indexing**), so your change may silently not apply.

```python
# WRONG (chained indexing: two steps)
df[df["age"] > 25]["salary"] = 0

# RIGHT (single .loc step)
df.loc[df["age"] > 25, "salary"] = 0

# If you want to work on a subset independently, make an explicit copy
sub = df[df["dept"] == "IT"].copy()
sub["salary"] = 0          # no warning, original unaffected
```
Newer pandas versions move towards **Copy-on-Write** (cleaner behavior), but writing `.loc[...] = ...` and using `.copy()` is the safe habit everywhere.

---

### 15. How do you add and delete columns/rows?
```python
df["bonus"] = df["salary"] * 0.1                         # add column
df = df.assign(total=lambda d: d["salary"] + d["bonus"]) # add (returns new df)

df = df.drop(columns=["bonus"])      # delete column (same as drop("bonus", axis=1))
df = df.drop(index=[0, 1])           # delete rows by index label
```
- `axis=0` → rows, `axis=1` → columns.
- Prefer **re-assigning** (`df = df.drop(...)`) over `inplace=True`. `inplace=True` returns `None`, blocks method chaining and isn't faster.

---

## 3. Data Cleaning (8)

### 16. How do you find missing values?
```python
df.isnull()                   # True/False table (isna() is the same)
df.isnull().sum()             # missing count per column
df.isnull().mean() * 100      # missing % per column
df.isnull().any()             # which columns have at least one NaN
df.info()                     # non-null counts
```

---

### 17. Difference between `dropna()` and `fillna()`?
- `dropna()` → **removes** rows/columns with missing values (you lose data).
- `fillna()` → **replaces** missing values (you keep data).

```python
df.dropna()                        # drop rows with ANY NaN
df.dropna(how="all")               # only rows where ALL values are NaN
df.dropna(subset=["salary"])       # check only this column
df.dropna(thresh=3)                # keep rows having at least 3 non-NaN values
df.dropna(axis=1)                  # drop columns with NaN

df.fillna(0)
df.fillna({"salary": df["salary"].median(), "dept": "Unknown"})   # per-column values
```

---

### 18. How do you decide how to handle missing values?

| Situation | Strategy |
|---|---|
| Very few missing rows | `dropna()` |
| Numeric, roughly symmetric | **Mean** |
| Numeric, skewed / has outliers | **Median** |
| Categorical | **Mode** or `"Unknown"` |
| Time series | `ffill()` / `bfill()` / `interpolate()` |
| Column >50-60% missing | Consider **dropping the column** |

```python
df["salary"] = df["salary"].fillna(df["salary"].median())
df["dept"] = df["dept"].fillna(df["dept"].mode()[0])
df["price"] = df["price"].ffill()            # carry last value forward
df["temp"] = df["temp"].interpolate()        # linear estimate
```
**ML tip:** Compute mean/median on the **training data only** and reuse for test data (avoids data leakage).

---

### 19. How do you find and remove duplicates?
```python
df.duplicated().sum()                          # count of duplicate rows
df[df.duplicated(keep=False)]                  # show ALL duplicated rows
df.drop_duplicates()                           # remove full-row duplicates
df.drop_duplicates(subset=["name", "age"], keep="first")   # based on columns
```
`keep="first"` (default) keeps first occurrence, `"last"` keeps last, `False` removes all duplicates.

---

### 20. How do you change data types?
```python
df["age"] = df["age"].astype(int)
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")        # bad values -> NaN
df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y", errors="coerce")
df["dept"] = df["dept"].astype("category")                         # saves memory
```
**Note:** A normal `int` column cannot hold `NaN`. Use the nullable type `"Int64"` (capital I) if needed.

---

### 21. How do you rename columns?
```python
df = df.rename(columns={"salary": "sal", "age": "years"})

# Clean all column names at once (very common in real data)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
```

---

### 22. Difference between `replace()`, `map()` and `apply()`?

| Method | Use | Note |
|---|---|---|
| `replace()` | Replace specific values | Unmatched values stay **unchanged** |
| `map()` | Map values using a dict/function (Series only) | Unmatched values become **NaN** |
| `apply()` | Run any function on each element/row/column | Most flexible, slowest |

```python
s = pd.Series(["M", "F", "M", "X"])
s.replace("M", "Male")                         # [Male, F, Male, X]
s.map({"M": "Male", "F": "Female"})            # [Male, Female, Male, NaN]
s.apply(lambda x: x.lower())
```

---

### 23. How do you work with text data in Pandas?
Use the **`.str` accessor** (vectorized string methods).
```python
s = pd.Series([" Amit Kumar ", "riya sharma"])
s.str.strip().str.title()                      # clean + capitalize
s.str.strip().str.split(" ", expand=True)      # split into columns
s.str.contains("kumar", case=False)            # True/False
s.str.replace("a", "@", regex=False)
s.str.len()
s.str.extract(r"(\d+)")                        # regex: grab digits
```

---

## 4. Transformation (6)

### 24. Difference between `apply()`, `map()` and `DataFrame.map()` (old `applymap()`)?

| Method | Works on | Applies function to |
|---|---|---|
| `Series.map()` | Series | each **element** (also accepts dict) |
| `Series.apply()` | Series | each **element** |
| `DataFrame.apply(axis=0/1)` | DataFrame | each **column** (axis=0) or each **row** (axis=1) |
| `DataFrame.map()` (old `applymap`) | DataFrame | each **element** of the whole DataFrame |

```python
df["name"].apply(len)
df["salary"].map(lambda x: x * 1.1)
df.apply(lambda row: row["salary"] / row["age"], axis=1)   # row-wise (slow)
df[["age", "salary"]].map(lambda x: x + 1)                 # element-wise (pandas >= 2.1)
```
**Interview tip:** Prefer **vectorized** operations (`df["a"] * 2`) over `apply` when possible. They are much faster.

---

### 25. How do you sort data?
```python
df.sort_values("salary", ascending=False)
df.sort_values(["dept", "salary"], ascending=[True, False])   # multi-column
df.sort_values("salary", na_position="first")
df.sort_index()                       # sort by index
df.nlargest(3, "salary")              # top 3 (faster than sort + head)
df.nsmallest(3, "salary")
```

---

### 26. What are `value_counts()`, `unique()` and `nunique()`?
```python
df["dept"].unique()                    # array of unique values
df["dept"].nunique()                   # number of unique values
df["dept"].value_counts()              # frequency of each value (sorted)
df["dept"].value_counts(normalize=True)  # as proportions (0 to 1)
df["dept"].value_counts(dropna=False)    # include NaN count
```
`value_counts()` is the quickest way to check **class imbalance** in a target column.

---

### 27. How do you create a new column based on conditions?
```python
# Two outcomes -> np.where
df["level"] = np.where(df["salary"] > 40000, "High", "Low")

# Multiple conditions -> np.select
conds = [df["age"] < 26, df["age"] < 30]
df["band"] = np.select(conds, ["junior", "mid"], default="senior")

# Numeric ranges -> pd.cut (fixed bins) / pd.qcut (equal-sized quantile bins)
df["age_group"] = pd.cut(df["age"], bins=[0, 25, 30, 100], labels=["young", "mid", "senior"])
df["salary_quartile"] = pd.qcut(df["salary"], q=4, labels=["Q1", "Q2", "Q3", "Q4"])
```
`cut` = **equal-width** bins you define. `qcut` = bins with **equal number of rows**.

---

### 28. How do you encode categorical variables?
```python
# One-hot encoding
pd.get_dummies(df, columns=["dept"])
pd.get_dummies(df, columns=["dept"], drop_first=True)   # avoids dummy variable trap

# Label (integer) encoding
df["dept_code"] = df["dept"].astype("category").cat.codes
```
- **One-hot** for **nominal** data (no order), e.g. city, department.
- **Label/ordinal** for data with order, e.g. low < medium < high.
- In ML pipelines, `sklearn`'s `OneHotEncoder` is preferred because it remembers categories for test data.

---

### 29. How do you detect outliers using the IQR method?
```python
q1, q3 = df["salary"].quantile([0.25, 0.75])
iqr = q3 - q1
lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr

outliers = df[(df["salary"] < lower) | (df["salary"] > upper)]
cleaned  = df[df["salary"].between(lower, upper)]
```
Alternative: **Z-score** `(x - mean) / std`, usually flag `|z| > 3`. Always **look at the data first** before removing outliers. Some are real and important (e.g. fraud).

---

## 5. GroupBy & Aggregation (5)

### 30. What is `groupby()`? Explain split-apply-combine.
`groupby()` follows **split → apply → combine**:
1. **Split** the data into groups by column value(s)
2. **Apply** a function (sum, mean, count, ...) to each group
3. **Combine** the results into a new object

```python
df.groupby("dept")["salary"].mean()
df.groupby(["dept", "gender"])["salary"].sum()          # multiple keys -> MultiIndex
df.groupby("dept", as_index=False)["salary"].mean()     # keep dept as a normal column
```

---

### 31. How do you apply multiple aggregations?
```python
df.groupby("dept")["salary"].agg(["mean", "max", "count"])

# Named aggregation (clean, readable column names)
df.groupby("dept").agg(
    avg_salary=("salary", "mean"),
    max_age=("age", "max"),
    headcount=("name", "count"),
)
```
**Note:** `count()` ignores NaN, `size()` counts all rows including NaN.

---

### 32. Difference between `agg()`, `transform()` and `apply()` in groupby?

| Method | Output shape | Typical use |
|---|---|---|
| `agg()` | **One row per group** | Summary table |
| `transform()` | **Same length as original** | Add group stats as a new column, fill NaN by group |
| `apply()` | Flexible (any shape) | Custom logic on each group (slowest) |

```python
df.groupby("dept")["salary"].agg("mean")                 # 1 value per dept

df["dept_avg"] = df.groupby("dept")["salary"].transform("mean")   # same length as df
df["diff_from_avg"] = df["salary"] - df["dept_avg"]
```

---

### 33. Difference between `pivot_table()` and `groupby()`?
Both summarize data. `pivot_table` gives a **spreadsheet-style cross table** (one variable on rows, another on columns) in one line. `groupby` is more general and returns a long-format result.

```python
pd.pivot_table(
    df, values="salary", index="dept", columns="gender",
    aggfunc="mean", fill_value=0, margins=True       # margins -> totals row/column
)

# Same idea with groupby
df.groupby(["dept", "gender"])["salary"].mean().unstack()
```

---

### 34. What is `crosstab()`?
Frequency table of **two (or more) categorical columns**.
```python
pd.crosstab(df["dept"], df["gender"])                          # counts
pd.crosstab(df["dept"], df["gender"], normalize="index")       # row-wise percentages
```

---

## 6. Combining & Reshaping Data (5)

### 35. What are the types of joins in `merge()`?
Same as SQL joins.

```python
emp = pd.DataFrame({"id": [1, 2, 3], "name": ["Amit", "Riya", "Karan"]})
sal = pd.DataFrame({"id": [2, 3, 4], "salary": [50000, 45000, 60000]})

pd.merge(emp, sal, on="id", how="inner")   # ids 2, 3        (only matching)
pd.merge(emp, sal, on="id", how="left")    # ids 1, 2, 3     (all from left, NaN where no match)
pd.merge(emp, sal, on="id", how="right")   # ids 2, 3, 4     (all from right)
pd.merge(emp, sal, on="id", how="outer")   # ids 1, 2, 3, 4  (everything)
```
Default is `how="inner"`.

---

### 36. Difference between `merge()`, `join()` and `concat()`?

| Method | What it does |
|---|---|
| `merge()` | SQL-style join on **column values** (or index) |
| `join()` | Join on the **index** (default `how="left"`) |
| `concat()` | **Stacks** DataFrames one below another (`axis=0`) or side by side (`axis=1`) |

Use **merge** when tables share a **key column**, **concat** when tables have the **same structure** (e.g. monthly files).

---

### 37. How does `concat()` work?
```python
pd.concat([df1, df2])                         # stack rows (index may repeat!)
pd.concat([df1, df2], ignore_index=True)      # fresh 0..n-1 index
pd.concat([df1, df2], axis=1)                 # side by side (aligns on index)
```
Columns that don't match are filled with `NaN`.

---

### 38. What is the difference between `melt()` and `pivot()`?
- `melt()` → **wide to long** (columns become rows).
- `pivot()` → **long to wide** (rows become columns).

```python
wide = pd.DataFrame({"name": ["A", "B"], "math": [90, 80], "sci": [70, 60]})

long = wide.melt(id_vars="name", var_name="subject", value_name="marks")
#   name subject  marks
# 0    A    math     90
# 1    B    math     80
# 2    A     sci     70
# 3    B     sci     60

long.pivot(index="name", columns="subject", values="marks")   # back to wide
```
Long format is what plotting libraries (seaborn) and many ML tools prefer.

---

### 39. What if the key columns have different names, or both tables share other column names?
```python
pd.merge(
    emp, dept,
    left_on="dept_id", right_on="id",     # different key names
    how="left",
    suffixes=("_emp", "_dept"),           # fix clashing column names (e.g. both have "name")
    indicator=True,                       # adds _merge column: both / left_only / right_only
    validate="m:1",                       # raises error if relationship isn't many-to-one
)
```
**Tip:** After a merge, always check the **row count**. If it exploded, you probably have duplicate keys (many-to-many join).

---

## 7. Time Series & Window Functions (3)

### 40. How do you work with dates in Pandas?
```python
df["date"] = pd.to_datetime(df["date"])

df["year"]    = df["date"].dt.year
df["month"]   = df["date"].dt.month
df["weekday"] = df["date"].dt.day_name()
df["quarter"] = df["date"].dt.quarter
df["days_since"] = (pd.Timestamp.today() - df["date"]).dt.days

df[df["date"] >= "2025-01-01"]            # filter by date
```
Use the **`.dt` accessor** for datetime columns (like `.str` for text).

---

### 41. What is `resample()`?
`resample()` is **groupby for time**: it changes the frequency of a time series (daily → monthly, etc.). Needs a **DatetimeIndex** (or `on="date"`).

```python
ts = df.set_index("date")
ts["sales"].resample("D").sum()      # daily total
ts["sales"].resample("W").mean()     # weekly average
ts["sales"].resample("ME").sum()     # month-end ("M" in older pandas)
```

---

### 42. What are `rolling()`, `shift()`, `diff()` and `pct_change()`?
```python
s = pd.Series([10, 20, 30, 40, 50])

s.rolling(window=3).mean()   # moving average -> [NaN, NaN, 20, 30, 40]
s.shift(1)                   # previous value  -> [NaN, 10, 20, 30, 40]
s.diff()                     # change vs previous -> [NaN, 10, 10, 10, 10]
s.pct_change()               # % change         -> [NaN, 1.0, 0.5, 0.33, 0.25]
s.cumsum()                   # running total    -> [10, 30, 60, 100, 150]
```
`shift()` is used to create **lag features** in time-series ML.

---

## 8. Performance & Large Data (3)

### 43. Why should you avoid loops in Pandas? What is vectorization?
**Vectorization** = applying an operation to the **whole column at once** (runs in optimized C code) instead of row by row in Python.

```python
# SLOW
for i, row in df.iterrows():
    df.loc[i, "total"] = row["price"] * row["qty"]

# FAST
df["total"] = df["price"] * df["qty"]
```
**Speed order (fast to slow):** vectorized ops > `np.where` / `.str` / `.dt` > `apply` > `itertuples()` > `iterrows()`.

---

### 44. How do you reduce the memory usage of a DataFrame?
```python
df.memory_usage(deep=True).sum()                       # check current usage

df["dept"] = df["dept"].astype("category")             # repeated text -> category
df["age"] = pd.to_numeric(df["age"], downcast="integer")   # int64 -> int8/16/32
df["salary"] = df["salary"].astype("float32")          # float64 -> float32
```
Also: load only needed columns (`usecols`), and set `dtype` while reading.

---

### 45. How do you handle a file too big for memory?
```python
total = 0
for chunk in pd.read_csv("big.csv", chunksize=100_000, usecols=["amount"]):
    total += chunk["amount"].sum()
```
Other options: `usecols` + `dtype`, store data in **Parquet** (smaller, faster than CSV), or use tools made for big data: **Dask, Polars, PySpark**.

---

## 9. Practical Coding (5)

### 46. Find the second-highest (nth-highest) salary.
```python
df = pd.DataFrame({"salary": [10, 50, 30, 50, 20]})

# Method 1: drop duplicates first, then nlargest
df["salary"].drop_duplicates().nlargest(2).iloc[-1]       # 30

# Method 2: dense rank
df[df["salary"].rank(method="dense", ascending=False) == 2]
```
**Tip:** Mention **duplicates** (`50` appears twice). Without `drop_duplicates()` you would wrongly get 50.

---

### 47. Find the top 2 highest-paid employees in each department.
```python
top2 = (
    df.sort_values("salary", ascending=False)
      .groupby("dept")
      .head(2)
)

# Alternative
df.groupby("dept", group_keys=False).apply(lambda g: g.nlargest(2, "salary"))
```

---

### 48. Keep only the latest record for each ID.
```python
latest = (
    df.sort_values("updated_at")
      .drop_duplicates(subset="id", keep="last")
)
```
Sort by date first, then keep the **last** occurrence per id.

---

### 49. Fill missing salaries with the average salary of that employee's department.
```python
df["salary"] = df["salary"].fillna(df.groupby("dept")["salary"].transform("mean"))
```
`transform` returns a Series the **same length as df**, so `fillna` can line it up row by row. This is the classic use of `transform`.

---

### 50. Create a missing-value report and drop columns with more than 50% missing.
```python
missing_pct = df.isnull().mean() * 100
print(missing_pct.sort_values(ascending=False))

cols_to_drop = missing_pct[missing_pct > 50].index
df = df.drop(columns=cols_to_drop)
```

---

# Bonus Section

## A. Quick Cheat Sheet

| Task | Code |
|---|---|
| Read / save CSV | `pd.read_csv("f.csv")` / `df.to_csv("f.csv", index=False)` |
| Overview | `df.head()`, `df.info()`, `df.describe()` |
| Select columns | `df["a"]` / `df[["a","b"]]` |
| Select by label / position | `df.loc[rows, cols]` / `df.iloc[rows, cols]` |
| Filter rows | `df[(df.a > 5) & (df.b == "x")]` |
| Missing values | `df.isnull().sum()`, `df.fillna(...)`, `df.dropna()` |
| Duplicates | `df.drop_duplicates()` |
| Change dtype | `df["a"].astype(int)`, `pd.to_datetime(...)` |
| Sort | `df.sort_values("a", ascending=False)` |
| Count categories | `df["a"].value_counts()` |
| Group + aggregate | `df.groupby("a")["b"].agg(["mean","sum"])` |
| Conditional column | `np.where(cond, x, y)` |
| Join tables | `pd.merge(a, b, on="id", how="left")` |
| Stack tables | `pd.concat([a, b], ignore_index=True)` |
| Wide to long | `df.melt(id_vars="id")` |
| One-hot encode | `pd.get_dummies(df, columns=["c"])` |
| Group stat as column | `df.groupby("g")["x"].transform("mean")` |

## B. Common Follow-up Questions Interviewers Ask

1. **What is a MultiIndex?** → An index with **multiple levels**. Created e.g. by `groupby` on two columns. Flatten with `reset_index()`.
2. **`df2 = df` vs `df2 = df.copy()`?** → `df2 = df` is just another **name for the same object**. `.copy()` creates an independent copy.
3. **How to select only numeric columns?** → `df.select_dtypes(include="number")`.
4. **Difference between `isnull()` and `isna()`?** → No difference, they are aliases.
5. **Difference between `NaN`, `None`, `NaT` and `pd.NA`?** → `NaN` = missing float, `None` = Python's null, `NaT` = missing datetime, `pd.NA` = newer unified missing value for nullable dtypes.
6. **How to get correlation?** → `df.corr(numeric_only=True)`.
7. **How to take a random sample / split data?** → `df.sample(frac=0.2, random_state=42)`.
8. **How to get the number of rows?** → `len(df)` or `df.shape[0]`. (`df.size` = rows × columns.)
9. **How to reorder columns?** → `df = df[["c", "a", "b"]]`.
10. **How to convert a DataFrame to NumPy / dict / list?** → `df.to_numpy()` / `df.to_dict()` / `df["a"].tolist()`.
11. **Why does `df["a"] == np.nan` not work?** → `NaN != NaN`. Use `df["a"].isnull()`.
12. **SQL vs Pandas:** `WHERE` → boolean filter, `GROUP BY` → `groupby`, `JOIN` → `merge`, `ORDER BY` → `sort_values`, `LIMIT` → `head`.

## C. Tips for Your First Interview (Fresher / Intern)

- **Pehle chhota answer do**, phir example. Lamba bolne se confuse ho jaoge.
- Agar answer nahi aata, bolo: *"I'm not sure about this, but my understanding is..."* Bluff mat karo. Honesty achi lagti hai.
- **Apne projects Pandas se connect karo.** Example: "In my Fraud Detection project I used Pandas to check missing values, remove duplicates, encode categorical columns and do groupby analysis before training the model."
- Coding question aaye to **pehle bolo ki tum kya approach lene wale ho**, phir likho.
- Data cleaning ke edge cases mention karo: missing values, duplicates, wrong dtypes, outliers, extra spaces in text.
- Interview se pehle ye 10 cheezein hand pe practice karo: **loc vs iloc, boolean filtering, missing values (dropna/fillna), groupby + agg, merge (join types), apply vs vectorization, value_counts, SettingWithCopyWarning, transform, pivot_table.** Yehi sabse zyada puchi jaati hain.
- "loc vs iloc" aur "merge vs join vs concat" almost har interview me aate hain.
- Dataset (Kaggle ka koi bhi) lo aur ek **mini EDA** khud karo: info → missing values → duplicates → groupby → chart. Interview me wahi story sunao.

## D. 5 Extra Practice Questions

1. Find employees whose salary is **above their department average**.
2. Find the **percentage of missing values** in each column.
3. Calculate **month-wise total sales** from a date column.
4. Find the **department with the highest average salary**.
5. Convert a **wide marks table** (name, math, sci) into **long format**.

**Hints:**
```python
# 1
df[df["salary"] > df.groupby("dept")["salary"].transform("mean")]
# 2
df.isnull().mean() * 100
# 3
df.groupby(df["date"].dt.to_period("M"))["sales"].sum()
# 4
df.groupby("dept")["salary"].mean().idxmax()
# 5
wide.melt(id_vars="name", var_name="subject", value_name="marks")
```

---

**Best of luck for your interview! 🚀 Confidence rakho, basics clear hain to sab ho jayega.**
