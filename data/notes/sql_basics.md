company: General
year: 2025
topic: sql
difficulty: easy
source: sql_cheat_sheet.pdf
---
## Window functions vs GROUP BY
GROUP BY collapses rows into one summary row per group. Window functions like ROW_NUMBER, RANK, and LAG compute values across a partition while keeping every individual row intact.
(page 2)

## Database indexing
B-tree indexes speed up equality and range queries from O(n) full table scans to O(log n) lookups, at the cost of slower writes and extra storage.
(page 5)
