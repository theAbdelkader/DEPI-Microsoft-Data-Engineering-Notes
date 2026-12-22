# Verification scope

Run `python tools/check.py` from the repository root after installing the dependencies. The script uses local fixtures and does not connect to a database server or cloud account.

| Area | Checks |
|---|---|
| Python | Local practice and trace scripts, Python assignment solutions and the reconciliation mini project |
| SQL | The common logic of the PostgreSQL workshops and the revenue report was run against an in-memory SQLite fixture. A native database server is needed to verify dialect-specific behavior |
| Notebook files | Stored outputs included for the two examples |
| Structure | Internal Markdown links, numbering, Python syntax, YAML structure and archive integrity |
| Outside local coverage | Native PostgreSQL, MySQL, SQL Server, MongoDB, Docker, Airflow, Spark, Talend and hosted CI were not run here |

Kafka examples illustrate event semantics in memory. Azure questions are design exercises.

[Back to setup](START.md)
