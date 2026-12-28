---
title: "Interview Daily — 2026-12-28"
date: 2026-12-28 07:47:00 +0530
layout: post
categories: [interview-daily]
---

# Interview Daily

### SDE-2 preparation digest · Monday, 28 December 2026

A concise, source-linked summary of recent interview experiences.

> Candidate-reported details and AI-generated preparation notes are kept separate.

---

## Today's snapshot

- **3** relevant company reports
- **3** distinct questions
- **2** worked preparation notes

## Reading checklist

<ul class="reading-checklist" data-edition="2026-12-28">
<li><label><input type="checkbox" data-task-id="q01-sirion"> Sirion: Explain the differences and use cases between SQL and NoSQL databases, and describe how to set up a Master-Slave replication mechanism for scaling MongoDB.</label></li>
<li><label><input type="checkbox" data-task-id="q02-sirion"> Sirion: Write a SQL query to find the Nth highest salary and the maximum/minimum salary from a table.</label></li>
<li><label><input type="checkbox" data-task-id="q03-sirion"> Sirion: Architectural questions regarding APIs, backend bottlenecks, and concurrency handling in past projects.</label></li>
</ul>

<p class="checklist-progress" data-progress-for="2026-12-28"></p>

---

## Company reports

### Sirion — Backend Software Engineer (SDE-2)

- **Location:** Gurgaon / Bengaluru, India (Hybrid)
- **Interview date:** Not stated
- **Report published:** Not stated

A candidate shared their complete interview process for a Backend Software Engineer (SDE-2) role at Sirion covering an OA, three technical rounds focusing on DSA and database architecture, and an HR round resulting in an offer.

**Interview rounds**

- **Online Assessment:** Topics not stated
- **Core CS & DSA:** Topics not stated
- **Round 3: Technical 2 — Databases & Projects (60 min):** SQL vs. NoSQL, MongoDB scaling and master-slave replication, SQL queries, Project architecture, APIs, Backend bottlenecks, Concurrency handling
  - SQL vs. NoSQL: Differences, use-cases, and setting up a Master-Slave replication mechanism for scaling MongoDB.
  - SQL Queries: Write a query to find the Nth highest salary and maximum/minimum salary from a table.
  - Project Deep Dive: Architectural questions on APIs, backend bottlenecks, and concurrency handling.
- **Advanced Problem Solving:** Topics not stated
- **HR Round:** Topics not stated

**Original report:** [Sirion Backend Software Engineer Interview Experience (All Rounds) | Frontend101](https://www.frontend101.com/blog/sirionlabs-backend-interview-experience)

### PayPay — SDE-2

- **Location:** Japan
- **Interview date:** Not stated
- **Report published:** Not stated

A candidate with 3.5 years of experience interviewed for an SDE-2 role at PayPay Japan, completing an HR screen, a technical/project deep dive round, and a managerial/HLD round before being rejected.

**Interview rounds**

- **Round 1: DSA Round:** Topics not stated
- **Round 2: HR Screening (30 min):** Topics not stated
- **Round 3: Technical + Project Deep Dive (60 min):** System design basics, HTTP status codes, Idempotency, Load balancers, Locks, ACID, Databases, Hash tables, Kafka, Whiteboard project architecture and technical decisions
- **Round 4: Managerial + HLD (60 min):** Motivations and past work

**Original report:** [PayPay Interview Experience for SDE-2 - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/paypay-interview-experience-for-sde-2)

### Postman — SDE2 Backend

- **Location:** Bengaluru, India
- **Interview date:** August 2026
- **Report published:** Not stated

A report detailing an SDE2 Backend interview loop at Postman in Bengaluru comprising an AI-assisted coding exercise, architecture deep dive, code review, and a project discussion.

**Interview rounds**

- **Round 1 — 75-minute programming exercise with AI tools:** Topics not stated
- **Round 2 — One-hour résumé and architecture deep dive:** Clarifying functional requirements and reliability goals, Request path and storage architecture, Handling dependency unavailability
- **Round 3 — Technical discussion:** Code review for logic, design, and edge cases
- **Round 4 — Technical discussion:** Walkthrough of a backend project, service boundaries, architectural choices, and testing

**Original report:** [Postman SDE2 Backend Interview Experience (Bengaluru, India ..., August 2026) | Frontend101](https://www.frontend101.com/blog/postman-backend-interview-2026-08-bengaluru)

---

## Questions to prepare

### Q01. Explain the differences and use cases between SQL and NoSQL databases, and describe how to set up a Master-Slave replication mechanism for scaling MongoDB.

**Sirion** · Round 3: Technical 2 — Databases & Projects (60 min) · Backend

**Reported context:** Discuss differences, use cases, and setting up a Master-Slave replication mechanism for scaling MongoDB.

**Source:** [Sirion Backend Software Engineer Interview Experience (All Rounds) | Frontend101](https://www.frontend101.com/blog/sirionlabs-backend-interview-experience)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

Systematic comparison between Relational (SQL) and Non-Relational (NoSQL) database systems across core dimensions (data model, ACID vs BASE, scalability, schema flexibility), followed by practical MongoDB replication architecture details (transitioning from deprecated master-slave terminology to modern MongoDB Replica Sets, configuration steps, oplog mechanics, and scaling read/write workloads).

**Assumptions**

- The term 'Master-Slave' mentioned in the question refers to MongoDB's Primary-Secondary Replica Set mechanism, as legacy master-slave was deprecated since MongoDB 3.2 and fully removed in MongoDB 4.0.
- Standard production deployment assumptions apply: odd number of voting members (e.g., 3 nodes) across different availability zones or failure domains.

**Step-by-step**

1. 1. Core Differences (SQL vs NoSQL): Contrast SQL (structured, relational, fixed schema, vertically scalable, strict ACID compliance, e.g., PostgreSQL, MySQL) against NoSQL (document, key-value, column-family, graph; dynamic/flexible schema, horizontally scalable via sharding, BASE consistency model, e.g., MongoDB, Cassandra).
2. 2. Use Cases: Detail when to choose SQL (financial transactions, enterprise ERP/CRM, complex multi-table joins, auditability) vs NoSQL (unstructured/semi-structured event logs, high-throughput write-heavy feeds, flexible product catalogs, real-time analytics where horizontal scale outpaces vertical limits).
3. 3. MongoDB Master-Slave Concept: Note that MongoDB deprecated legacy master-slave replication in favor of Replica Sets (Primary-Secondary architecture) which provide automated failover, consensus via Raft-like election, and data redundancy.
4. 4. Replica Set Architecture: Minimum recommended topology is 3 nodes (1 Primary, 2 Secondaries, or 1 Primary, 1 Secondary, 1 Arbiter). Writes are routed to the Primary, which commits changes to its local 'oplog.rs' (operations log). Secondaries asynchronously pull and apply oplog entries.
5. 5. Setup Steps: (a) Start mongod instances with '--replSet <rs_name>' and distinct ports/data paths; (b) Connect via mongosh to one instance; (c) Initialize via 'rs.initiate({ _id: "rs0", members: [{ _id: 0, host: "host1:27017" }, { _id: 1, host: "host2:27017" }, { _id: 2, host: "host3:27017" }] })'; (d) Validate status via 'rs.status()'.
6. 6. Scaling Reads & Writes: Scale reads by directing queries to secondaries using read preferences ('secondary' or 'secondaryPreferred') with caveat of eventual consistency / stale reads. Note that replication does NOT scale write throughput; write scaling requires MongoDB Sharding (sharded clusters with mongos router and config servers).

**Complexity:** Time: N/A for conceptual architecture; Space: N/A for conceptual architecture.

**Design notes and trade-offs**

- Replication vs Sharding: Replica sets provide fault tolerance, high availability, and read scaling; they do not increase write capacity. Sharding is required for horizontal write scaling.
- Consistency vs Availability (CAP): Reading from Secondaries yields eventual consistency. Network partitions can cause replication lag; uncommitted writes on an isolated primary can be rolled back upon rejoining if 'w: majority' was not enforced.
- Write Concern vs Latency: 'w: 1' returns fast but risks data loss if primary dies before replicating; 'w: majority' guarantees durability across a majority of nodes before acknowledging at the expense of higher write latency.

**Follow-up practice**

- What happens during a primary node failure, and how does the election process prevent split-brain?
- How does the MongoDB oplog handle idempotency when secondaries replay operations?
- How do you handle secondary lag when scaling heavy analytical reads?

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

### Q02. Write a SQL query to find the Nth highest salary and the maximum/minimum salary from a table.

**Sirion** · Round 3: Technical 2 — Databases & Projects (60 min) · Backend

**Reported context:** Write queries to retrieve the Nth highest salary along with maximum and minimum salary from a table.

**Source:** [Sirion Backend Software Engineer Interview Experience (All Rounds) | Frontend101](https://www.frontend101.com/blog/sirionlabs-backend-interview-experience)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

Provide standard, robust SQL solutions for: (1) Finding the Nth highest salary handling duplicates and ties using window functions (DENSE_RANK) as well as subquery/OFFSET approaches, and (2) Retrieving the overall maximum and minimum salary using aggregate functions.

**Assumptions**

- Target table is named 'Employee' with column 'salary'.
- The problem requires distinct salary evaluation (ties should count as the same rank).
- Dialect is standard ANSI SQL compatible with modern relational engines (PostgreSQL, MySQL 8+, Oracle, MS SQL Server).

**Step-by-step**

1. 1. Identify the Table Schema: Assume an 'Employee' table with at least 'id' (INT, PK) and 'salary' (DECIMAL/INT).
2. 2. Finding Minimum and Maximum Salary: Use aggregate functions 'SELECT MIN(salary) AS min_salary, MAX(salary) AS max_salary FROM Employee;'. These execute in a single scan or B-tree index lookup.
3. 3. Finding Nth Highest Salary - Strategy A (Window Function - Recommended for ANSI SQL): Use 'DENSE_RANK() OVER (ORDER BY salary DESC)'. Unlike 'RANK()', 'DENSE_RANK()' ensures that identical salaries share a rank and consecutive ranks are not skipped (e.g., 100, 100, 90 gives ranks 1, 1, 2). Filter on 'rank_num = N'.
4. 4. Finding Nth Highest Salary - Strategy B (LIMIT/OFFSET): Use 'SELECT DISTINCT salary FROM Employee ORDER BY salary DESC LIMIT 1 OFFSET (N - 1);'. This is simple and dialect-specific (MySQL/PostgreSQL), requiring N to be known or parameterized.
5. 5. Finding Nth Highest Salary - Strategy C (Correlated Subquery - Pure portable SQL): 'SELECT MAX(salary) FROM Employee e1 WHERE N - 1 = (SELECT COUNT(DISTINCT e2.salary) FROM Employee e2 WHERE e2.salary > e1.salary);'.
6. 6. Handling Edge Cases: Handle cases where the table has fewer than N distinct salaries by wrapping or using outer queries to ensure NULL is returned if N exceeds available distinct ranks.

**Complexity:** Time: MIN/MAX: O(1) with B-Tree index on salary, O(M) without index (table scan of M rows). Nth Highest (DENSE_RANK/ORDER BY): O(M log M) sort without index, or O(N) index scan with descending index.; Space: O(1) auxiliary memory if processed with index streaming; O(M) working memory for sorting in-memory/temp table without index..

**Design notes and trade-offs**

- DENSE_RANK vs RANK: DENSE_RANK accounts for ties naturally without skipping numbers. If two employees share the 1st highest salary, the next distinct salary is ranked 2, which matches business intuition for '2nd highest distinct salary'.
- LIMIT/OFFSET performance: Large OFFSET (e.g., OFFSET 1000000) causes the engine to scan and discard 1,000,000 records before returning the row.
- Index utilization: An index on 'salary DESC' optimizes both MIN/MAX (first and last leaf nodes) and sorted retrieval.

**Follow-up practice**

- How would you wrap the Nth highest query into a stored procedure or user-defined function in MySQL/PostgreSQL?
- How do you return the entire employee record (not just the scalar salary) for all employees earning the Nth highest salary?
- How do you optimize this query when the Employee table contains 500 million rows?

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

### Q03. Architectural questions regarding APIs, backend bottlenecks, and concurrency handling in past projects.

**Sirion** · Round 3: Technical 2 — Databases & Projects (60 min) · Backend

**Reported context:** Project deep dive focused on candidate's project architecture, APIs, backend bottlenecks, and concurrency handling.

**Source:** [Sirion Backend Software Engineer Interview Experience (All Rounds) | Frontend101](https://www.frontend101.com/blog/sirionlabs-backend-interview-experience)

*Not enough source detail for a reliable worked explanation. The reported question is preserved without inventing constraints.*

---

## Trend watch

No repeated question pattern is supported by today's reports.

---

## Sources

- [Sirion Backend Software Engineer Interview Experience (All Rounds) | Frontend101](https://www.frontend101.com/blog/sirionlabs-backend-interview-experience) — published: Not supplied by search provider
- [Postman SDE2 Backend Interview Experience (Bengaluru, India ..., August 2026) | Frontend101](https://www.frontend101.com/blog/postman-backend-interview-2026-08-bengaluru) — published: Not supplied by search provider
- [PayPay Interview Experience for SDE-2 - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/paypay-interview-experience-for-sde-2) — published: Not supplied by search provider

---

*Interview reports are candidate-submitted/public posts and may be incomplete. Generated explanations are study aids; verify assumptions and code independently.*

<script src="{{ '/assets/js/checklist.js' | relative_url }}" defer></script>
