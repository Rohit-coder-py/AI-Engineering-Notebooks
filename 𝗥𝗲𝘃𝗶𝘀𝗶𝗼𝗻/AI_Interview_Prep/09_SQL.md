# SQL

**1. Joins?** INNER (matching in both), LEFT (all left + matches), RIGHT, FULL (all), CROSS.
**2. WHERE vs HAVING?** WHERE filters rows before grouping; HAVING filters groups after aggregation.
**3. GROUP BY with aggregates?** COUNT, SUM, AVG, MIN, MAX.
**4. Primary key vs foreign key?** PK uniquely identifies a row; FK references PK of another table.
**5. Normalization?** Organising tables to reduce redundancy (1NF, 2NF, 3NF).
**6. DELETE vs TRUNCATE vs DROP?** DELETE removes rows (can filter, rollback); TRUNCATE empties table fast; DROP removes the table.
**7. View, stored procedure?** View = saved query as virtual table. Procedure = saved set of SQL statements.
**8. Window functions?** `ROW_NUMBER() OVER (PARTITION BY dept ORDER BY salary DESC)`, RANK, DENSE_RANK, running totals.
**9. Second highest salary?**
```sql
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```
**10. Find duplicates?**
```sql
SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;
```
