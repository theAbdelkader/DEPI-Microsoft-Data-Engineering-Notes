# Microsoft Data Engineering · 66 study sessions

**Ahmed Abdelkader**　/　Digital Egypt Pioneers Initiative · 2026

A personal study guide in Egyptian Arabic with English technical terms. I use five small orders to follow one question through SQL, Python and data pipelines. **How can two reports show the same revenue when one has lost an order?**

[Start here](START.md) · [Practice data](data/README.md) · [Quizzes](Quizzes/README.md) · [Assignments](Assignments/README.md) · [Solutions](Solutions/README.md) · [Mini projects](Mini-Projects/README.md) · [Cheat sheets](Cheat-Sheets/README.md) · [Resources](Resources/README.md)

## لو دي أول زيارة

في [ملف الطلبات](data/orders.csv) بدّل الطلب 105 بنسخة من 102 في نسخة تجريبية. عدد الطلبات هيفضل 5 والمدفوع هيفضل 280. تقرير المبيعات ممكن يعدّي الاختبار رغم إن فيه طلب اختفى. [جلسة فحص البيانات](Lectures/40-validation-and-reconciliation/README.md) بتكشف الخطأ بالمفاتيح.

| Learning path | Try this |
|---|---|
| Start from zero | [01 · First prompt](Lectures/01-prompt-design/README.md) → [03 · Data lifecycle](Lectures/03-data-engineering-lifecycle/README.md) → [08 · Python](Lectures/08-python-types-and-operators/README.md) |
| Follow the money | [16 · SELECT](Lectures/16-select-and-filtering/README.md) → [19 · JOIN](Lectures/19-joins-and-fanout/README.md) → [35 · Pandas](Lectures/35-merge-and-groupby/README.md) → [40 · Reconciliation](Lectures/40-validation-and-reconciliation/README.md) |
| Design a reliable job | [39 · CDC](Lectures/39-incremental-loads-and-cdc/README.md) → [44 · Airflow](Lectures/44-airflow-dags/README.md) → [52 · Kafka](Lectures/52-kafka-consumer-groups/README.md) → [63 · CI](Lectures/63-ci-and-deployment/README.md) |
| Test yourself | [Cross-topic challenges](Quizzes/Challenges.md) · [Three mini projects](Mini-Projects/README.md) |

> These are reconstructed study notes and original practice exercises based on my DEPI track outline and revision material. The sequence is for self-study. It does not represent an official timetable, instructor transcript or assessment. Azure is conceptual. Spark includes one optional local demo. The retrieval example is supplementary.

## Session index

### Prompt Engineering

- [01 · Prompt Design](Lectures/01-prompt-design/README.md)
- [02 · Few Shot and Evaluation](Lectures/02-few-shot-and-evaluation/README.md)

### Data Engineering Fundamentals

- [03 · Data Engineering Lifecycle](Lectures/03-data-engineering-lifecycle/README.md)
- [04 · Data Sources and Contracts](Lectures/04-data-sources-and-contracts/README.md)
- [05 · Operational and Analytical Storage](Lectures/05-operational-and-analytical-storage/README.md)
- [06 · Batch and Streaming](Lectures/06-batch-and-streaming/README.md)
- [07 · Quality Governance and Reliability](Lectures/07-quality-governance-and-reliability/README.md)

### Programming Essentials

- [08 · Python Types and Operators](Lectures/08-python-types-and-operators/README.md)
- [09 · Conditions and Loops](Lectures/09-conditions-and-loops/README.md)
- [10 · Collections and Complexity](Lectures/10-collections-and-complexity/README.md)
- [11 · Functions and Errors](Lectures/11-functions-and-errors/README.md)
- [12 · Classes and Objects](Lectures/12-classes-and-objects/README.md)
- [13 · REST APIs and JSON](Lectures/13-rest-apis-and-json/README.md)

### SQL and Database Management

- [14 · Relational Design](Lectures/14-relational-design/README.md)
- [15 · SQL Dialects and DDL](Lectures/15-sql-dialects-and-ddl/README.md)
- [16 · Select and Filtering](Lectures/16-select-and-filtering/README.md)
- [17 · Nulls and Aggregation](Lectures/17-nulls-and-aggregation/README.md)
- [18 · Grouping and Having](Lectures/18-grouping-and-having/README.md)
- [19 · Joins and Fanout](Lectures/19-joins-and-fanout/README.md)
- [20 · Subqueries and CTEs](Lectures/20-subqueries-and-ctes/README.md)
- [21 · Window Functions](Lectures/21-window-functions/README.md)
- [22 · Transactions and Isolation](Lectures/22-transactions-and-isolation/README.md)
- [23 · Indexes and Query Plans](Lectures/23-indexes-and-query-plans/README.md)
- [24 · Views and Database Logic](Lectures/24-views-and-database-logic/README.md)
- [25 · MongoDB Documents and Aggregation](Lectures/25-mongodb-documents-and-aggregation/README.md)

### Data Warehousing

- [26 · Warehouse Architecture](Lectures/26-warehouse-architecture/README.md)
- [27 · Grain and Measures](Lectures/27-grain-and-measures/README.md)
- [28 · Star and Snowflake](Lectures/28-star-and-snowflake/README.md)
- [29 · Fact Table Patterns](Lectures/29-fact-table-patterns/README.md)
- [30 · SCD and OLAP](Lectures/30-scd-and-olap/README.md)

### Advanced Python

- [31 · NumPy Arrays](Lectures/31-numpy-arrays/README.md)
- [32 · Broadcasting and Statistics](Lectures/32-broadcasting-and-statistics/README.md)
- [33 · Pandas Inspection](Lectures/33-pandas-inspection/README.md)
- [34 · Cleaning with Pandas](Lectures/34-cleaning-with-pandas/README.md)
- [35 · Merge and GroupBy](Lectures/35-merge-and-groupby/README.md)
- [36 · Generators and Files](Lectures/36-generators-and-files/README.md)
- [37 · Python Data Jobs](Lectures/37-python-data-jobs/README.md)

### Data Pipelines

- [38 · ETL and ELT](Lectures/38-etl-and-elt/README.md)
- [39 · Incremental Loads and CDC](Lectures/39-incremental-loads-and-cdc/README.md)
- [40 · Validation and Reconciliation](Lectures/40-validation-and-reconciliation/README.md)
- [41 · Talend Jobs](Lectures/41-talend-jobs/README.md)
- [42 · Talend Mapping](Lectures/42-talend-mapping/README.md)
- [43 · Talend Context and Recovery](Lectures/43-talend-context-and-recovery/README.md)
- [44 · Airflow DAGs](Lectures/44-airflow-dags/README.md)
- [45 · Airflow Intervals and XCom](Lectures/45-airflow-intervals-and-xcom/README.md)
- [46 · Pipeline Failures and Monitoring](Lectures/46-pipeline-failures-and-monitoring/README.md)

### Big Data Processing

- [47 · Distributed Processing](Lectures/47-distributed-processing/README.md)
- [48 · Spark Architecture](Lectures/48-spark-architecture/README.md)
- [49 · Spark Execution and Tuning](Lectures/49-spark-execution-and-tuning/README.md)
- [50 · File Formats and Lake Tables](Lectures/50-file-formats-and-lake-tables/README.md)
- [51 · Kafka Fundamentals](Lectures/51-kafka-fundamentals/README.md)
- [52 · Kafka Consumer Groups](Lectures/52-kafka-consumer-groups/README.md)
- [53 · Event Time and Streaming](Lectures/53-event-time-and-streaming/README.md)

### Microsoft Azure · Theory

- [54 · Azure Resource Model](Lectures/54-azure-resource-model/README.md)
- [55 · Azure Storage and ADLS](Lectures/55-azure-storage-and-adls/README.md)
- [56 · Azure Data Factory](Lectures/56-azure-data-factory/README.md)
- [57 · Synapse Analytics](Lectures/57-synapse-analytics/README.md)
- [58 · Azure Processing Choices](Lectures/58-azure-processing-choices/README.md)
- [59 · Identity Governance and Cost](Lectures/59-identity-governance-and-cost/README.md)

### Deployment and DevOps

- [60 · Git and Collaboration](Lectures/60-git-and-collaboration/README.md)
- [61 · Docker Images and Containers](Lectures/61-docker-images-and-containers/README.md)
- [62 · Docker Compose and Networking](Lectures/62-docker-compose-and-networking/README.md)
- [63 · CI and Deployment](Lectures/63-ci-and-deployment/README.md)

### AI for Data Engineers

- [64 · AI and Machine Learning](Lectures/64-ai-and-machine-learning/README.md)
- [65 · AI Data Pipelines](Lectures/65-ai-data-pipelines/README.md)
- [66 · Responsible AI and Retrieval](Lectures/66-responsible-ai-and-retrieval/README.md)
