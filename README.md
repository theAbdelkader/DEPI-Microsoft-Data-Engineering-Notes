<div align="center">

# Microsoft Data Engineering Notes

**Ahmed Abdelkader · Digital Egypt Pioneers Initiative · 2026**

![Sessions](https://img.shields.io/badge/Study_sessions-66-164E63?style=flat-square)
![Quizzes](https://img.shields.io/badge/Block_quizzes-16-047857?style=flat-square)
![Assignments](https://img.shields.io/badge/Assignments-10-92400E?style=flat-square)
![Language](https://img.shields.io/badge/Notes-Egyptian_Arabic-4338CA?style=flat-square)

[Getting started](START.md) · [Quizzes](Quizzes/README.md) · [Assignments](Assignments/README.md) · [Solutions](Solutions/README.md) · [Mini projects](Mini-Projects/README.md)

</div>

## About

I organized my six months on the DEPI Microsoft Data Engineer track into a study guide for Arabic-speaking learners. I explain the reasoning in Egyptian Arabic and keep the technical vocabulary in English so you can move between the notes, code and documentation.

A small dataset connects the SQL, Python and pipeline lessons. You can trace individual orders, check your calculations by hand and see how a reporting error survives a seemingly successful data load.

## Where to start

| Goal | Suggested route |
|---|---|
| Learn from the beginning | [Prompt design](Lectures/01-prompt-design/README.md) → [Data lifecycle](Lectures/03-data-engineering-lifecycle/README.md) → [Python](Lectures/08-python-types-and-operators/README.md) |
| Practice SQL | [Filtering](Lectures/16-select-and-filtering/README.md) → [Join workshop](Lectures/19-joins-and-fanout/README.md) → [Revenue report](Assignments/03.md) |
| Explore pipeline reliability | [Incremental loads](Lectures/39-incremental-loads-and-cdc/README.md) → [Airflow](Lectures/44-airflow-dags/README.md) → [Recovery case](Assignments/07.md) |
| Test your judgment | [11 cross-topic challenges](Quizzes/Challenges.md) · [Mini projects](Mini-Projects/README.md) |

## Curriculum

| Sessions | Module | Focus |
|---|---|---|
| 01–02 | [Prompt Engineering](./Lectures/01-prompt-design/README.md) | Metric definitions, structured prompts and evaluation |
| 03–07 | [Data Engineering Fundamentals](./Lectures/03-data-engineering-lifecycle/README.md) | Contracts, architecture, processing modes and reliability |
| 08–13 | [Programming Essentials](./Lectures/08-python-types-and-operators/README.md) | Python, collections, exceptions, objects and APIs |
| 14–25 | [SQL & Database Management](./Lectures/14-relational-design/README.md) | Relational design, three SQL dialects and MongoDB |
| 26–30 | [Data Warehousing](./Lectures/26-warehouse-architecture/README.md) | Grain, dimensional models, historical data and OLAP |
| 31–37 | [Advanced Python](./Lectures/31-numpy-arrays/README.md) | NumPy, Pandas, generators and repeatable jobs |
| 38–46 | [Data Pipelines](./Lectures/38-etl-and-elt/README.md) | Incremental loads, Talend, Airflow and recovery |
| 47–53 | [Big Data Processing](./Lectures/47-distributed-processing/README.md) | Spark, file layout, Kafka and event time |
| 54–59 | [Microsoft Azure](./Lectures/54-azure-resource-model/README.md) | Storage, ADF, Synapse and architecture decisions |
| 60–63 | [Deployment & DevOps](./Lectures/60-git-and-collaboration/README.md) | Git, Docker, Compose and CI |
| 64–66 | [AI for Data Engineers](./Lectures/64-ai-and-machine-learning/README.md) | Leakage, feature timing and retrieval evaluation |

## Session directory

Expand any module to open a lesson.

<details>
<summary>01 · Prompt Engineering · 01–02</summary>

- [01 · Prompt Design](Lectures/01-prompt-design/README.md) — Define the metric first
- [02 · Few Shot and Evaluation](Lectures/02-few-shot-and-evaluation/README.md) — Build a fair test

</details>

<details>
<summary>02 · Data Engineering Fundamentals · 03–07</summary>

- [03 · Data Engineering Lifecycle](Lectures/03-data-engineering-lifecycle/README.md) — Trace a late reading
- [04 · Data Sources and Contracts](Lectures/04-data-sources-and-contracts/README.md) — Decide what one record means
- [05 · Operational and Analytical Storage](Lectures/05-operational-and-analytical-storage/README.md) — Read pattern before storage
- [06 · Batch and Streaming](Lectures/06-batch-and-streaming/README.md) — Latency budget
- [07 · Quality Governance and Reliability](Lectures/07-quality-governance-and-reliability/README.md) — Quality gates

</details>

<details>
<summary>03 · Programming Essentials · 08–13</summary>

- [08 · Python Types and Operators](Lectures/08-python-types-and-operators/README.md) — Parse at the boundary
- [09 · Conditions and Loops](Lectures/09-conditions-and-loops/README.md) — Trace the loop
- [10 · Collections and Complexity](Lectures/10-collections-and-complexity/README.md) — Choose the lookup
- [11 · Functions and Errors](Lectures/11-functions-and-errors/README.md) — Function contract
- [12 · Classes and Objects](Lectures/12-classes-and-objects/README.md) — Separate state from behavior
- [13 · REST APIs and JSON](Lectures/13-rest-apis-and-json/README.md) — Read every page

</details>

<details>
<summary>04 · SQL & Database Management · 14–25</summary>

- [14 · Relational Design](Lectures/14-relational-design/README.md) — From a spreadsheet to tables
- [15 · SQL Dialects and DDL](Lectures/15-sql-dialects-and-ddl/README.md) — Choose constraints on purpose
- [16 · Select and Filtering](Lectures/16-select-and-filtering/README.md) — Read a query from the inside
- [17 · Nulls and Aggregation](Lectures/17-nulls-and-aggregation/README.md) — Three-valued logic
- [18 · Grouping and Having](Lectures/18-grouping-and-having/README.md) — Build groups by hand
- [19 · Joins and Fanout](Lectures/19-joins-and-fanout/README.md) — Count matches before summing
- [20 · Subqueries and CTEs](Lectures/20-subqueries-and-ctes/README.md) — Reason about the inner result
- [21 · Window Functions](Lectures/21-window-functions/README.md) — Partition order and frame
- [22 · Transactions and Isolation](Lectures/22-transactions-and-isolation/README.md) — Two sessions one item
- [23 · Indexes and Query Plans](Lectures/23-indexes-and-query-plans/README.md) — What the optimizer sees
- [24 · Views and Database Logic](Lectures/24-views-and-database-logic/README.md) — Decide when to compute
- [25 · MongoDB Documents and Aggregation](Lectures/25-mongodb-documents-and-aggregation/README.md) — Model for the read

</details>

<details>
<summary>05 · Data Warehousing · 26–30</summary>

- [26 · Warehouse Architecture](Lectures/26-warehouse-architecture/README.md) — One customer across systems
- [27 · Grain and Measures](Lectures/27-grain-and-measures/README.md) — The grain test
- [28 · Star and Snowflake](Lectures/28-star-and-snowflake/README.md) — Two clocks in one fact
- [29 · Fact Table Patterns](Lectures/29-fact-table-patterns/README.md) — Events versus snapshots
- [30 · SCD and OLAP](Lectures/30-scd-and-olap/README.md) — Build a timeline

</details>

<details>
<summary>06 · Advanced Python · 31–37</summary>

- [31 · NumPy Arrays](Lectures/31-numpy-arrays/README.md) — Shape before arithmetic
- [32 · Broadcasting and Statistics](Lectures/32-broadcasting-and-statistics/README.md) — Line up the axes
- [33 · Pandas Inspection](Lectures/33-pandas-inspection/README.md) — Inspect the imported data
- [34 · Cleaning with Pandas](Lectures/34-cleaning-with-pandas/README.md) — Preserve evidence
- [35 · Merge and GroupBy](Lectures/35-merge-and-groupby/README.md) — Audit a merge
- [36 · Generators and Files](Lectures/36-generators-and-files/README.md) — Stream a large file
- [37 · Python Data Jobs](Lectures/37-python-data-jobs/README.md) — Separate parse and commit

</details>

<details>
<summary>07 · Data Pipelines · 38–46</summary>

- [38 · ETL and ELT](Lectures/38-etl-and-elt/README.md) — Choose a transformation boundary
- [39 · Incremental Loads and CDC](Lectures/39-incremental-loads-and-cdc/README.md) — Checkpoint walkthrough
- [40 · Validation and Reconciliation](Lectures/40-validation-and-reconciliation/README.md) — Catch a balanced error
- [41 · Talend Jobs](Lectures/41-talend-jobs/README.md) — Set up the first flow
- [42 · Talend Mapping](Lectures/42-talend-mapping/README.md) — Design exclusive outputs
- [43 · Talend Context and Recovery](Lectures/43-talend-context-and-recovery/README.md) — Recover after partial writes
- [44 · Airflow DAGs](Lectures/44-airflow-dags/README.md) — Find the critical path
- [45 · Airflow Intervals and XCom](Lectures/45-airflow-intervals-and-xcom/README.md) — The run date trap
- [46 · Pipeline Failures and Monitoring](Lectures/46-pipeline-failures-and-monitoring/README.md) — Retry with a budget

</details>

<details>
<summary>08 · Big Data Processing · 47–53</summary>

- [47 · Distributed Processing](Lectures/47-distributed-processing/README.md) — Measure the bottleneck
- [48 · Spark Architecture](Lectures/48-spark-architecture/README.md) — Jobs stages and tasks
- [49 · Spark Execution and Tuning](Lectures/49-spark-execution-and-tuning/README.md) — Reduce movement
- [50 · File Formats and Lake Tables](Lectures/50-file-formats-and-lake-tables/README.md) — Read less data
- [51 · Kafka Fundamentals](Lectures/51-kafka-fundamentals/README.md) — An event is a fact
- [52 · Kafka Consumer Groups](Lectures/52-kafka-consumer-groups/README.md) — Track the next offset
- [53 · Event Time and Streaming](Lectures/53-event-time-and-streaming/README.md) — Windows on paper

</details>

<details>
<summary>09 · Microsoft Azure · 54–59</summary>

- [54 · Azure Resource Model](Lectures/54-azure-resource-model/README.md) — Draw ownership boundaries
- [55 · Azure Storage and ADLS](Lectures/55-azure-storage-and-adls/README.md) — Plan the lifetime of a file
- [56 · Azure Data Factory](Lectures/56-azure-data-factory/README.md) — Follow one copy activity
- [57 · Synapse Analytics](Lectures/57-synapse-analytics/README.md) — Estimate data movement
- [58 · Azure Processing Choices](Lectures/58-azure-processing-choices/README.md) — Make a latency budget
- [59 · Identity Governance and Cost](Lectures/59-identity-governance-and-cost/README.md) — Review an access request

</details>

<details>
<summary>10 · Deployment & DevOps · 60–63</summary>

- [60 · Git and Collaboration](Lectures/60-git-and-collaboration/README.md) — Follow a file through Git
- [61 · Docker Images and Containers](Lectures/61-docker-images-and-containers/README.md) — Build once run twice
- [62 · Docker Compose and Networking](Lectures/62-docker-compose-and-networking/README.md) — Trace the connection
- [63 · CI and Deployment](Lectures/63-ci-and-deployment/README.md) — Read a CI failure

</details>

<details>
<summary>11 · AI for Data Engineers · 64–66</summary>

- [64 · AI and Machine Learning](Lectures/64-ai-and-machine-learning/README.md) — Define the prediction time
- [65 · AI Data Pipelines](Lectures/65-ai-data-pipelines/README.md) — Recreate a feature
- [66 · Responsible AI and Retrieval](Lectures/66-responsible-ai-and-retrieval/README.md) — Inspect retrieval separately

</details>

## Practice and review

Each lesson includes a worked example and a short practice prompt with a collapsible walkthrough. Every three to five lessons, a block quiz brings the ideas together. The ten larger assignments have separate briefs, acceptance criteria and answer guides.

- [16 quizzes · 132 questions](Quizzes/README.md)
- [10 integrated assignments](Assignments/README.md)
- [Three mini projects](Mini-Projects/README.md)
- [Sample datasets](data/README.md) · [Revision notes](Cheat-Sheets/README.md) · [Further reading](Resources/README.md)
- [Local setup](START.md) · [What has been tested](CHECKS.md)

## Study scope

This independent guide reconstructs a learning sequence from the track outline and revision material. The examples and exercises are for self-study. Azure is covered through design exercises. Spark is conceptual with one optional PySpark demo. The retrieval case is supplementary.

**Ahmed Abdelkader** · [GitHub profile](https://github.com/theAbdelkader)
