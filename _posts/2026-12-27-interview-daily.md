---
title: "Interview Daily — 2026-12-27"
date: 2026-12-27 07:47:00 +0530
layout: post
categories: [interview-daily]
---

# Interview Daily

### The SDE-2 interview newspaper · Sunday, 27 December 2026

A source-linked digest of recently discovered interview experiences, reported questions and practical preparation explanations.

> Editorial standard: reported interview details are kept separate from AI-generated solutions. A post's publication date is not assumed to be its interview date.

---

## Front page

- **2** reports passed the relevance check.
- **2** distinct questions were extracted.
- **1** questions received worked preparation explanations.
- **30** unique source URLs were reviewed by the extraction stage.

## Company dispatches

### PayPay — SDE-2

**Location:** Japan  
**Post published:** Not stated  
**Interview date:** Not stated  
**Evidence confidence:** High

A candidate with 3.5 years of experience interviewed for an SDE-2 role at PayPay Japan. The loop included an online assessment with 4 DSA questions, an HR screening, and a 60-minute technical and project deep dive covering fundamental backend and distributed systems topics.

**Round 1: Online Assessment**
Topics: Data Structures & Algorithms

**Round 2: HR Screening**
Topics: HR Screening

**Round 3: Technical + Project Deep Dive**
Topics: System Design Basics, HTTP Status Codes, Idempotency, Load Balancers, Locks, ACID, Databases, Hash Tables, Kafka

**Original report:** [PayPay Interview Experience for SDE-2 - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/paypay-interview-experience-for-sde-2)

### Walmart — Senior Software Engineer (IN4)

**Location:** Not stated  
**Post published:** Not stated  
**Interview date:** April 2026  
**Evidence confidence:** High

A candidate documented their April 2026 interview for a Senior Software Engineer (IN4) role at Walmart across three rounds covering coding, low-level design/patterns, and system design for a high-scale e-commerce flash sale scenario.

**R1: Coding**
Topics: Coding

**R2: Project Discussion + LLD**
Topics: Low-Level Design, Design Patterns, High-Level Design Trade-offs
- Discussion around common design patterns used in my own projects and how they're used. Strategy, Observer, Builder, Factory etc

**R3: System Design**
Topics: System Design, SQL vs NoSQL, ElasticSearch, Concurrency, Optimistic Locking
- Design an E-commerce app which supports high scale and handles peak traffic surge scenarios during flash sale.

**Original report:** [Walmart SSE(IN4) Interview Experience | April 2026 - Discuss - LeetCode](https://leetcode.com/discuss/post/8299285)

## The question desk

### Q01. Discuss common design patterns used in your projects and how they are applied, including Strategy, Observer, Builder, and Factory patterns.

**Company:** Walmart · **Round:** R2: Project Discussion + LLD · **Type:** LLD

Candidate interviewed for a Senior Software Engineer (IN4) role at Walmart covering coding, project discussion with low-level design, and high-scale system design.

**Reported context:** Discussion around common design patterns used in candidate's own projects and their real-world applications, covering Strategy, Observer, Builder, Factory, etc.

**Report source:** [Walmart SSE(IN4) Interview Experience | April 2026 - Discuss - LeetCode](https://leetcode.com/discuss/post/8299285)

*The available report does not provide enough detail for a reliable worked solution. The wording above is preserved without adding missing constraints.*

### Q02. Design an E-commerce app which supports high scale and handles peak traffic surge scenarios during flash sale.

**Company:** Walmart · **Round:** R3: System Design · **Type:** HLD

Candidate interviewed for a Senior Software Engineer (IN4) role at Walmart covering coding, project discussion with low-level design, and high-scale system design.

**Reported context:** The application must support high scale and handle peak traffic surge scenarios during flash sales. Related round topics included SQL vs NoSQL, ElasticSearch, concurrency, and optimistic locking.

**Report source:** [Walmart SSE(IN4) Interview Experience | April 2026 - Discuss - LeetCode](https://leetcode.com/discuss/post/8299285)

**Preparation solution**

Architect a tiered e-commerce platform designed for extreme flash-sale traffic surges using layer-by-layer traffic shedding, CQRS, multi-level caching, search offloading with Elasticsearch, distributed inventory pre-allocation via Redis and Lua scripts, and asynchronous order processing backed by Kafka and an RDBMS with optimistic locking.

**Assumptions**

- Peak traffic reaches 500,000 to 1,000,000 requests per second (RPS) during a nationwide flash sale.
- Flash sale inventory is strictly limited (e.g., 10,000 units of a heavily discounted item), meaning contention on a single item is extremely high.
- Users must not be charged if an item is out of stock (no overselling allowed).
- Payment integration has a strict timeout window (e.g., 10-15 minutes reservation expiration).

*AI-generated preparation explanation. Code has not been compiled or executed by this pipeline.*

## Trend watch

Not enough independent company-level evidence to call out a recurring question this edition.

## Practice next

- [LLD] Discuss common design patterns used in your projects and how they are applied, including Strategy, Observer, Builder, and Factory patterns. — reported at Walmart.
- [HLD] Design an E-commerce app which supports high scale and handles peak traffic surge scenarios during flash sale. — reported at Walmart.

## Sources

- [Walmart SSE(IN4) Interview Experience | April 2026 - Discuss - LeetCode](https://leetcode.com/discuss/post/8299285) — published date: Not supplied by search provider.
- [PayPay Interview Experience for SDE-2 - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/paypay-interview-experience-for-sde-2) — published date: Not supplied by search provider.

---

*Interview Daily is an independent preparation digest. Interview reports are candidate-submitted/public posts and may be incomplete or anecdotal. Generated solution explanations are study aids; verify code and assumptions before relying on them.*
