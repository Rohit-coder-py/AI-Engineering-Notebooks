"""
DSA TIME COMPLEXITY TEST
Instructions:
1. Read each function carefully.
2. For every question, write:
   - Time complexity (Big O)
   - A short explanation of your reasoning
3. Assume n is a non-negative integer and loops execute normally.
4. For questions with if/else, use WORST-CASE time complexity.
5. Do not run the functions; analyze the code.

When finished, send this file back. I will evaluate your answers honestly
and tell you whether you are ready to move to Video 2: Arrays.
"""

# QUESTION 1 — Easy
def question_1(n):
    for i in range(n):
        print(i)

    for j in range(n):
        print(j * 2)

# Your answer: In this question 1, there is a function and there is a loop in which `i` is running. First of all it is `n` and then again `n`. The time complexity of this function is O(n)



# QUESTION 2 — Easy
def question_2(n):
    print("Start")
    print(n)
    print("End")

#complexity : O(1)

# QUESTION 3 — Easy/Medium
def question_3(n):
    for i in range(n):
        for j in range(n):
            print(i, j)

# Your answer: O(n2) thats sqaure beacuse it evaluates a quadratic mathematical equation


# QUESTION 4 — Medium
def question_4(n):
    i = 1
    while i < n:
        i *= 2
        
O(log n)

# Your answer:
# Complexity:
# Reason:


# QUESTION 5 — Medium
def question_5(n):
    for i in range(n):
        print(i)

    for j in range(n):
        for k in range(n):
            print(j, k)

# Your answer:
# Complexity:
# Reason:


# QUESTION 6 — Medium
def question_6(n):
    for i in range(n):
        j = 1
        while j < n:
            j *= 2

# Your answer:
# Complexity:
# Reason:


# QUESTION 7 — Medium
def question_7(n):
    for i in range(n):
        for j in range(i):
            print(i, j)

# Your answer:
# Complexity:
# Reason:


# QUESTION 8 — Medium/Hard
def question_8(n):
    if n > 100:
        for i in range(n):
            print(i)
    else:
        for i in range(n):
            for j in range(n):
                print(i, j)

# Your answer (worst case):
# Complexity:
# Reason:


# QUESTION 9 — Hard
def question_9(n):
    i = n
    while i > 1:
        for j in range(n):
            print(i, j)
        i //= 2

# Your answer:
# Complexity:
# Reason:


# QUESTION 10 — Hard
def question_10(n):
    for i in range(n):
        print(i)

    i = 1
    while i < n:
        for j in range(n):
            print(i, j)
        i *= 2

    for a in range(n):
        for b in range(n):
            for c in range(n):
                print(a, b, c)

# Your answer:
# Complexity:
# Reason:
