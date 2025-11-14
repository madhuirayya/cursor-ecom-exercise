# Cursor Ecom Exercise

Files:
- data/*.csv : synthetic e-commerce data
- ingest.py : loads CSVs into ecom.db (SQLite)
- queries.sql : join queries / aggregation

How to run:
1. pip install pandas
2. python ingest.py
3. sqlite3 ecom.db < queries.sql

Or use Python to run queries if sqlite3 not available.
