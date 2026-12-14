# SQL & Python Practice

Structured repository combining **MySQL 8.0** relational database exercises (modeling, reporting queries, views, and least-privilege access patterns) with incremental **Python 3** fundamentals practice.

## Repository Structure

- `sql/it-assets/` — IT Asset & Support Ticket database schema (`InnoDB`, `utf8mb4`), normalized foreign keys, reporting `VIEW`, `JOIN`/`GROUP BY` queries, and read-only `GRANT` example.
- `python/30-days-of-python/` — Step-by-step Python exercises following PEP 8 naming conventions (`snake_case`) and clean code separation.

## Running Locally

### MySQL 8.0
```bash
mysql -u root -p < sql/it-assets/01_schema.sql
mysql -u root -p < sql/it-assets/02_queries_and_security.sql