# Questions for the SQL route

These questions need the failure table (counting, grouping, filtering).
The manuals cannot answer them.

1. Which aircraft had the most hydraulic pump failures (HYD-101)?
2. What is the average downtime in hours for each error code?
3. What is the common root cause for aircraft FX-109?
4. What is the most common root cause for aircraft FX-103?
5. Quels sont les 3 techniciens qui ont traité le plus de pannes de freins (BRK-310) ?

## Why these five
- Q1 tests a filter plus a count by aircraft (finds the planted pattern).
- Q2 tests an average grouped by code.
- Q3 tests dates (grouping by month).
- Q4 tests a filter on one aircraft, then grouping by a text column (root_cause).
- Q5 tests a question in French that must be translated and routed to SQL.