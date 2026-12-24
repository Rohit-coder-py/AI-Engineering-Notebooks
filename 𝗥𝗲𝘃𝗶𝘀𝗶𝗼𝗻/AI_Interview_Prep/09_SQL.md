# SQL

**1. Explain the types of joins.**
"INNER returns only matching rows. LEFT returns everything from the left table plus matches. RIGHT does the opposite. FULL returns all rows from both, and CROSS gives every combination."

**2. WHERE vs HAVING?**
"WHERE filters rows before grouping, and HAVING filters groups after aggregation."

**3. What are GROUP BY and aggregate functions?**
"GROUP BY puts rows with the same value together, and then we use COUNT, SUM, AVG, MIN or MAX on each group."

**4. Primary key vs foreign key?**
"A primary key uniquely identifies each row. A foreign key links to a key in another table and keeps the relationship valid."

**5. What is normalization?**
"It's organising tables to reduce duplicate data and avoid update problems. The common levels are 1NF, 2NF and 3NF."

**6. DELETE vs TRUNCATE vs DROP?**
"DELETE removes rows and can use WHERE. TRUNCATE quickly removes all rows but keeps the table. DROP removes the table itself. Rollback behaviour depends on the database."

**7. What are views and stored procedures?**
"A view is a saved query that behaves like a virtual table. A stored procedure is saved logic in the database that we can call with parameters."

**8. What are window functions?**
"They calculate across related rows without collapsing them. For example, ROW_NUMBER, RANK, DENSE_RANK or a running total, using OVER."

**9. Find the second highest salary.**
"I can take the maximum salary that's lower than the overall maximum."
```sql
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

**10. Find duplicate emails.**
"I group by email and keep the groups with more than one row."
```sql
SELECT email, COUNT(*) FROM users
GROUP BY email HAVING COUNT(*) > 1;
```

**11. What is an index? (new)**
"It helps the database find rows faster, like the index of a book. The trade-off is extra storage and slower writes."

**12. UNION vs UNION ALL? (new)**
"UNION removes duplicates, while UNION ALL keeps them and is usually faster."

**13. Top earner in each department? (new)**
```sql
SELECT * FROM (
  SELECT *, RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS rnk
  FROM employees
) t WHERE rnk = 1;
```
"I rank salaries inside each department and keep rank one, so ties are included."
