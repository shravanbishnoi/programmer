from lib import *

subject("dbms", "Database Management Systems", 1,
        "ER model, relational model, normalization, SQL, indexing, query processing, transactions.")

topic("dbms", "d-basics", "DBMS basics & architecture", r"""
## Why a DBMS (vs file system)
File systems suffer from **redundancy, inconsistency, difficult access, integrity problems, atomicity problems, concurrent-access anomalies and security problems**. A DBMS solves these.

## Three-schema (ANSI/SPARC) architecture
```mermaid
flowchart TB
  V1["View 1"] --> C
  V2["View 2"] --> C
  V3["View 3"] --> C
  C["Conceptual (logical) schema"] --> I["Internal (physical) schema"]
  I --> D[("Stored data")]
```
- **Logical data independence**: change conceptual schema without changing views (harder).
- **Physical data independence**: change internal schema without changing conceptual schema (easier).

## Languages
| Type | Commands |
|---|---|
| DDL | CREATE, ALTER, DROP, TRUNCATE, RENAME |
| DML | SELECT, INSERT, UPDATE, DELETE |
| DCL | GRANT, REVOKE |
| TCL | COMMIT, ROLLBACK, SAVEPOINT |

## Data models
Hierarchical (tree, IMS) → Network (graph, CODASYL) → Relational (tables, E.F. Codd 1970) → Object-oriented / Object-relational → NoSQL (key-value, document, column, graph).

## Key people & terms
- **E.F. Codd** — relational model, 12 rules (actually 13: Rule 0–12).
- **Peter Chen** — ER model (1976).
- **DBA** — defines schema, storage, access, backup & recovery.
- **Data dictionary / catalog** — “data about data” (metadata).
""")

topic("dbms", "d-er", "ER model", r"""
## Notation (Chen)
| Symbol | Meaning |
|---|---|
| Rectangle | Entity set |
| Double rectangle | Weak entity |
| Diamond | Relationship |
| Double diamond | Identifying relationship |
| Ellipse | Attribute |
| Double ellipse | Multivalued attribute |
| Dashed ellipse | Derived attribute (e.g. age from DOB) |
| Underline | Primary key |
| Dashed underline | Partial key (discriminator) of a weak entity |
| Double line | Total participation |

```mermaid
erDiagram
  STUDENT ||--o{ ENROLLS : makes
  COURSE ||--o{ ENROLLS : has
  STUDENT { int roll PK
            string name }
  COURSE { string code PK
           string title }
  ENROLLS { int roll FK
            string code FK
            string grade }
```

## Cardinality → tables (mapping rules)
- **1:1** → put the key of one side into the other (prefer the total-participation side).
- **1:N** → put the key of the **1 side** into the **N side** table.
- **M:N** → new table with both keys (composite PK) + relationship attributes.
- **Multivalued attribute** → separate table.
- **Weak entity** → table with owner’s PK + partial key as PK.

## Generalisation / specialisation
- **Generalisation** = bottom-up (Car, Truck → Vehicle).
- **Specialisation** = top-down.
- **Aggregation** = treating a relationship as an entity.
- Constraints: disjoint / overlapping; total / partial.

> **Trap:** Minimum tables for a binary M:N relationship with two strong entities = **3**; for 1:N = **2**.
""")

topic("dbms", "d-relational", "Relational model, keys & algebra", r"""
## Terms
Relation = table, tuple = row, attribute = column, **degree** = number of columns, **cardinality** = number of rows, domain = allowed values.

## Keys
| Key | Definition |
|---|---|
| Super key | any set of attributes that uniquely identifies a tuple |
| Candidate key | minimal super key |
| Primary key | chosen candidate key (not NULL) |
| Alternate key | candidate keys not chosen |
| Foreign key | refers to the PK of another (or same) relation |
| Composite key | key with more than one attribute |

Number of super keys with n attributes where one attribute A is a candidate key = **2ⁿ⁻¹**.

## Integrity constraints
Domain, **entity integrity** (PK not NULL), **referential integrity** (FK must match a PK or be NULL), key constraints.

## Relational algebra
| Operator | Symbol | Note |
|---|---|---|
| Select | σ | rows |
| Project | π | columns, removes duplicates |
| Union | ∪ | union-compatible |
| Set difference | − | |
| Cartesian product | × | m·n rows |
| Rename | ρ | |
| Join | ⋈ | natural, theta, equi, outer |
| Division | ÷ | “for all” queries |
| Intersection | ∩ | = R − (R − S) |

Basic (fundamental) operators: **σ, π, ∪, −, ×, ρ**. Others are derived.

- Natural join removes duplicate common columns. Outer joins keep unmatched rows (left ⟕, right ⟖, full ⟗).
- **Tuple relational calculus** {t | P(t)} and **domain relational calculus** are non-procedural; relational algebra is procedural.
""")

topic("dbms", "d-norm", "Functional dependency & normalization", r"""
## Functional dependency
X → Y: same X value ⇒ same Y value.

**Armstrong’s axioms** (sound & complete): Reflexivity, Augmentation, Transitivity. Derived: Union, Decomposition, Pseudo-transitivity.

**Attribute closure X⁺** — find all attributes X determines. If X⁺ = all attributes, X is a super key.

```steps
R(A,B,C,D,E), F = {A→B, B→C, C→D, D→E}. Find A⁺
Start: A⁺ = {A}
A→B gives {A,B}
B→C gives {A,B,C}
C→D gives {A,B,C,D}
D→E gives {A,B,C,D,E} = all ⇒ A is a candidate key
```

## Normal forms ladder
```mermaid
flowchart TB
  U["Unnormalised"] -->|atomic values| N1["1NF"]
  N1 -->|no partial dependency| N2["2NF"]
  N2 -->|no transitive dependency| N3["3NF"]
  N3 -->|every determinant is a super key| BC["BCNF"]
  BC -->|no multivalued dependency| N4["4NF"]
  N4 -->|no join dependency| N5["5NF"]
```
| NF | Rule |
|---|---|
| 1NF | atomic (single-valued) attributes |
| 2NF | 1NF + no non-prime attribute depends on **part** of a candidate key |
| 3NF | for every X→A: X is a super key **or** A is prime |
| BCNF | for every X→A: X is a super key |
| 4NF | BCNF + no non-trivial multivalued dependency |
| 5NF (PJNF) | no non-trivial join dependency |

## Decomposition properties
- **Lossless join**: R1 ∩ R2 → R1 or R1 ∩ R2 → R2.
- **Dependency preserving**: (F1 ∪ F2)⁺ = F⁺.
- 3NF: a decomposition that is both lossless **and** dependency-preserving **always exists** (synthesis algorithm). BCNF: a lossless decomposition always exists, but it is **not always** dependency-preserving.

## Anomalies removed
Insertion, deletion and update anomalies — the reason we normalise.

> **Trap:** If a relation has only two attributes, it is always in BCNF.
""")

topic("dbms", "d-sql", "SQL — queries, views, triggers, procedures", r"""
## Query skeleton (execution order)
```sql
SELECT   dept, COUNT(*) AS n        -- 5
FROM     emp                         -- 1
WHERE    salary > 30000              -- 2
GROUP BY dept                        -- 3
HAVING   COUNT(*) > 5                -- 4
ORDER BY n DESC;                     -- 6
```
- **WHERE** filters rows before grouping; **HAVING** filters groups.
- Aggregates: COUNT, SUM, AVG, MIN, MAX — all ignore NULLs except **COUNT(*)**.
- `NULL = NULL` is **unknown**; use `IS NULL`.

## DELETE vs TRUNCATE vs DROP
| | DELETE | TRUNCATE | DROP |
|---|---|---|---|
| Type | DML | DDL | DDL |
| WHERE allowed | yes | no | no |
| Rollback | yes | usually no | no |
| Structure kept | yes | yes | no |

## Joins
`INNER`, `LEFT/RIGHT/FULL OUTER`, `CROSS`, `SELF`. A cross join of m and n rows gives m×n.

## Subqueries
`IN`, `EXISTS`, `ANY`, `ALL`; correlated subquery runs once per outer row.

## View
```sql
CREATE VIEW high_paid AS
  SELECT id, name FROM emp WHERE salary > 50000;
```
Virtual table; updatable only if simple (single table, no GROUP BY/DISTINCT/aggregate). **Materialized view** stores the result.

## Stored procedure skeleton
```sql
CREATE PROCEDURE raise_salary(IN p_id INT, IN p_pct DECIMAL(5,2))
BEGIN
  UPDATE emp SET salary = salary * (1 + p_pct/100) WHERE id = p_id;
END;
CALL raise_salary(101, 10);
```

## Trigger skeleton (Event–Condition–Action)
```sql
CREATE TRIGGER trg_audit
AFTER UPDATE ON emp
FOR EACH ROW
WHEN (NEW.salary <> OLD.salary)
BEGIN
  INSERT INTO emp_audit VALUES (OLD.id, OLD.salary, NEW.salary, SYSDATE);
END;
```
- BEFORE / AFTER / INSTEAD OF (views); row-level vs statement-level.

## Embedded SQL
SQL inside a host language (C, Java). Statements start with `EXEC SQL`, host variables prefixed with `:`, results read with a **cursor** (DECLARE → OPEN → FETCH → CLOSE). Dynamic SQL builds statements at runtime.

## Constraints
`PRIMARY KEY`, `FOREIGN KEY … ON DELETE CASCADE / SET NULL`, `UNIQUE` (allows NULL), `NOT NULL`, `CHECK`, `DEFAULT`.
""")

topic("dbms", "d-storage", "File organization & indexing (B / B+ trees)", r"""
## File organisations
| Organisation | Good for |
|---|---|
| Heap (pile) | fast insert, bulk load |
| Sequential (sorted) | range scans |
| Hashed | equality search (`=`) |
| Clustered | related records stored together |

## Indexes
- **Primary index**: on ordering key field of a sorted file — sparse (one entry per block).
- **Clustering index**: on ordering non-key field.
- **Secondary index**: on non-ordering field — **dense** (one entry per record).
- **Dense** = entry for every search-key value; **sparse** = for some values (needs sorted file).
- **Multilevel index** = index on the index → a tree.

## B-tree vs B+ tree
| | B-tree | B+ tree |
|---|---|---|
| Data pointers | internal + leaf nodes | **only leaf** nodes |
| Leaves linked | no | **yes** (range queries) |
| Search key repeated | no | yes (in internal & leaf) |
| Fan-out | lower | higher (shallower tree) |

Order *p* B+ tree internal node: at most p pointers, at least ⌈p/2⌉ (root at least 2). Tree is always **balanced**.

```steps
Insert into a B+ tree leaf of max 3 keys: [10, 20, 30] + 25
Leaf overflows: [10, 20, 25, 30]
Split into [10, 20] and [25, 30]
Copy up the first key of the right leaf (25) to the parent
In internal-node splits the middle key is moved up (not copied)
```

## Hashing
Static hashing → overflow chains. **Extendible hashing** (directory doubles, global/local depth) and **linear hashing** grow gracefully.

## Block calculations
Blocking factor bfr = ⌊B / R⌋. Blocks = ⌈r / bfr⌉. Binary search on b blocks ≈ ⌈log₂ b⌉ accesses.
""")

topic("dbms", "d-query", "Query processing & optimization", r"""
## Pipeline
```mermaid
flowchart TB
  Q["SQL query"] --> P["Parser & translator"]
  P --> RA["Relational algebra expression"]
  RA --> O["Optimizer (uses statistics)"]
  O --> EP["Execution plan"]
  EP --> E["Evaluation engine"]
  E --> R["Result"]
```

## Heuristic rules
1. Perform **selection** as early as possible.
2. Perform **projection** early.
3. Replace × followed by σ with a **join**.
4. Do the most restrictive join first.

## Join algorithms
| Algorithm | Idea | Cost (blocks) |
|---|---|---|
| Nested loop | every r with every s | nr·bs + br |
| Block nested loop | per block | br·bs + br |
| Indexed nested loop | index on inner | br + nr·c |
| Sort-merge | sort both, merge | sort cost + br + bs |
| Hash join | partition by hash | 3(br + bs) |

Cost-based optimisation uses catalogue statistics (number of tuples, distinct values, histograms). **Query tree** leaves = relations, internal nodes = operators.
""")

topic("dbms", "d-txn", "Transactions, concurrency & recovery", r"""
## ACID
| Property | Ensured by |
|---|---|
| Atomicity | recovery manager (undo) |
| Consistency | programmer + constraints |
| Isolation | concurrency control |
| Durability | recovery manager (redo, logs) |

## Transaction states
```mermaid
stateDiagram-v2
  [*] --> Active
  Active --> PartiallyCommitted: last statement
  PartiallyCommitted --> Committed: write to disk OK
  Active --> Failed: error
  PartiallyCommitted --> Failed: error
  Failed --> Aborted: rollback
  Committed --> [*]
  Aborted --> [*]
```

## Problems without control
Lost update (W-W), dirty read (W-R, uncommitted), unrepeatable read (R-W), phantom read.

## Serializability
- **Conflict serializable** ⇔ precedence graph has **no cycle**. Conflicts = same item, different transactions, at least one write.
- **View serializable** is wider; every conflict-serializable schedule is view-serializable.
- Recoverable → Cascadeless → Strict (each a subset of the previous).

## Locking: Two-Phase Locking
```steps
Growing phase: T acquires locks (S for read, X for write), releases none
Lock point: T holds all the locks it needs
Shrinking phase: T releases locks, acquires none
Basic 2PL ⇒ conflict serializability, but deadlocks possible
Strict 2PL: hold X-locks till commit ⇒ cascadeless
Rigorous 2PL: hold all locks till commit
```
Lock compatibility: S–S ✔, S–X ✘, X–X ✘.

## Deadlock handling
- **Wait-die** (non-preemptive): older waits, younger dies.
- **Wound-wait** (preemptive): older wounds (aborts) younger, younger waits.
- Detection with a **wait-for graph** (cycle ⇒ deadlock).

## Timestamp ordering
Older transaction (smaller TS) gets priority; **Thomas write rule** ignores obsolete writes.

## Recovery
- **Log-based**: <T start>, <T, X, old, new>, <T commit>.
- **Deferred update**: NO-UNDO/REDO. **Immediate update**: UNDO/REDO.
- **Checkpoint** limits log scanning. **ARIES** uses WAL (write-ahead logging), analysis–redo–undo.
- **Shadow paging**: no log needed, copy-on-write page table.
""")

topic("dbms", "d-adv", "OODB, distributed DB, warehousing & NoSQL", r"""
- **OODBMS**: objects, classes, inheritance, OID (object identifier). Query language **OQL** (ODMG standard).
- **ORDBMS**: relational + user-defined types, nested tables (Oracle, PostgreSQL).
- **Distributed DB**: fragmentation (horizontal, vertical, mixed), replication, transparency; commit via **Two-Phase Commit (2PC)**.

```seq
actors: Coordinator, Site A, Site B
Coordinator->Site A: PREPARE
Coordinator->Site B: PREPARE
Site A->Coordinator: READY (vote yes)
Site B->Coordinator: READY (vote yes)
note: All voted yes → decision is COMMIT
Coordinator->Site A: COMMIT
Coordinator->Site B: COMMIT
Site A->Coordinator: ACK
Site B->Coordinator: ACK
```

- **Data warehouse**: subject-oriented, integrated, time-variant, non-volatile (Bill Inmon). **ETL** loads it. Star schema (fact + dimensions) vs snowflake (normalised dimensions).
- **OLTP** vs **OLAP**: many short transactions vs complex analytical queries; OLAP operations: roll-up, drill-down, slice, dice, pivot.
- **Data mining**: association rules (support, confidence; Apriori), classification, clustering.
- **NoSQL**: CAP theorem — Consistency, Availability, Partition tolerance (pick 2). BASE vs ACID. MongoDB (document), Cassandra (column), Redis (key-value), Neo4j (graph).
""")

mcqs("d-basics", [
 ("Which level of data abstraction describes how data is actually stored?", "Physical | Logical | View | Conceptual", 0, "Physical (internal) level."),
 ("Ability to change the conceptual schema without changing application programs is:", "Physical data independence | Logical data independence | Data abstraction | Data integrity", 1, "Logical data independence (harder to achieve)."),
 ("Which is a DDL command?", "INSERT | UPDATE | ALTER | SELECT", 2, "ALTER changes structure."),
 ("GRANT and REVOKE belong to:", "DDL | DML | DCL | TCL", 2, "Data Control Language."),
 ("The relational model was proposed by:", "Peter Chen | E.F. Codd | Bill Inmon | Charles Bachman", 1, "Codd, 1970."),
 ("Metadata is stored in the:", "Data dictionary | Log file | Index | Buffer", 0, "Data dictionary / system catalog."),
 ("Which data model uses a tree structure?", "Network | Hierarchical | Relational | Object", 1, "Hierarchical (e.g. IBM IMS)."),
 ("Which is NOT a disadvantage of a file-processing system?", "Data redundancy | Data isolation | Concurrent access anomalies | Data independence", 3, "Data independence is an advantage of a DBMS."),
 ("SAVEPOINT is a:", "DDL command | TCL command | DCL command | DML command", 1, "Transaction Control Language."),
])

mcqs("d-er", [
 ("In an ER diagram, a double ellipse represents:", "Derived attribute | Multivalued attribute | Key attribute | Composite attribute", 1, "Multivalued attribute."),
 ("A weak entity set is identified by:", "Its own primary key | Owner’s key + partial key | Only partial key | A foreign key alone", 1, "Owner entity’s PK + discriminator."),
 ("Minimum number of tables for two strong entities with an M:N relationship:", "1 | 2 | 3 | 4", 2, "Two entity tables + one relationship table."),
 ("Minimum tables for two strong entities with a 1:N relationship (no relationship attributes):", "1 | 2 | 3 | 4", 1, "FK goes in the N side."),
 ("A dashed ellipse in an ER diagram denotes:", "Multivalued attribute | Derived attribute | Weak entity | Key attribute", 1, "Derived attribute (e.g. age)."),
 ("Bottom-up process of combining entity sets into a higher-level entity is:", "Specialisation | Generalisation | Aggregation | Association", 1, "Generalisation."),
 ("Treating a relationship set as an entity is called:", "Generalisation | Aggregation | Specialisation | Composition", 1, "Aggregation."),
 ("Double line between an entity and a relationship shows:", "Partial participation | Total participation | One-to-one | Weak key", 1, "Total participation."),
 ("The ER model was introduced by:", "Codd | Peter Chen | Boyce | Date", 1, "Peter Chen, 1976."),
 ("In 1:N mapping, the foreign key is placed in the table on the:", "1 side | N side | New table | Either side", 1, "Many side holds the FK."),
])

mcqs("d-relational", [
 ("Number of attributes in a relation is called its:", "Cardinality | Degree | Domain | Arity of tuples", 1, "Degree."),
 ("A minimal super key is a:", "Primary key | Candidate key | Foreign key | Alternate key", 1, "Candidate key."),
 ("Entity integrity states that:", "FK must match a PK | PK cannot be NULL | Values must be atomic | No duplicates in any column", 1, "Primary key attributes cannot be NULL."),
 ("R has 4 attributes and A alone is a candidate key (the only one). Number of super keys:", "4 | 8 | 15 | 16", 1, "2ⁿ⁻¹ = 2³ = 8."),
 ("Which is NOT a fundamental relational algebra operation?", "Select | Union | Intersection | Cartesian product", 2, "Intersection is derived: R − (R − S)."),
 ("Relation R has 10 tuples and S has 20. R × S has:", "30 tuples | 200 tuples | 10 tuples | 20 tuples", 1, "10 × 20 = 200."),
 ("Division operator in relational algebra is used for queries with:", "‘for all’ | ‘there exists’ | ‘not exists’ | ‘order by’", 0, "Division answers universal queries."),
 ("Projection (π) in relational algebra:", "keeps duplicate rows | removes duplicate rows | selects rows | joins tables", 1, "As a set operation, π eliminates duplicates."),
 ("Left outer join keeps:", "Only matching rows | All rows of left relation | All rows of right relation | No NULLs", 1, "Unmatched left rows padded with NULLs."),
 ("Relational algebra is:", "Procedural | Non-procedural | Declarative only | Graphical", 0, "It specifies how; calculus specifies what."),
 ("A foreign key value must:", "Be unique | Match a PK value or be NULL | Never be NULL | Be numeric", 1, "Referential integrity."),
])

mcqs("d-norm", [
 ("R(A,B,C,D) with F = {A→B, B→C, C→D}. Candidate key:", "A | B | AB | AC", 0, "A⁺ = ABCD."),
 ("2NF removes:", "Transitive dependency | Partial dependency | Multivalued dependency | Join dependency", 1, "No partial dependency on a candidate key."),
 ("3NF removes:", "Partial dependency | Transitive dependency of non-prime attributes | MVD | Join dependency", 1, "3NF removes transitive dependencies."),
 ("A relation in BCNF requires that for every non-trivial FD X→Y:", "Y is prime | X is a super key | X is prime | Y is a key", 1, "Every determinant must be a super key."),
 ("4NF deals with:", "Functional dependency | Multivalued dependency | Join dependency | Transitive dependency", 1, "Non-trivial MVDs."),
 ("5NF is also called:", "DKNF | PJNF | ENF | BCNF", 1, "Project-Join Normal Form."),
 ("For which normal form can a lossless AND dependency-preserving decomposition always be found?", "BCNF | 3NF | 4NF | 5NF", 1, "The 3NF synthesis algorithm guarantees both; BCNF may lose dependencies."),
 ("Armstrong’s axioms include reflexivity, augmentation and:", "Union | Transitivity | Decomposition | Pseudo-transitivity", 1, "Transitivity; others are derived rules."),
 ("A relation with only two attributes is always in:", "2NF only | 3NF only | BCNF | Not normalised", 2, "Any two-attribute relation is in BCNF."),
 ("Decomposition of R into R1 and R2 is lossless if:", "R1 ∪ R2 → R | R1 ∩ R2 → R1 or R1 ∩ R2 → R2 | R1 ∩ R2 = ∅ | R1 → R2", 1, "Common attributes must be a key of one part."),
 ("R(A,B,C) with F = {AB→C, C→A}. Highest normal form:", "2NF | 3NF | BCNF | 1NF", 1, "Keys AB and BC; C→A has non-super-key LHS but A is prime → 3NF, not BCNF."),
 ("Atomic attribute values are required by:", "1NF | 2NF | 3NF | BCNF", 0, "First normal form."),
 ("Normalisation mainly aims to reduce:", "Query speed | Redundancy and anomalies | Security | Indexes", 1, "Insert/update/delete anomalies."),
 ("If A→B and A→C, then A→BC by:", "Union rule | Decomposition | Augmentation | Transitivity", 0, "Union rule."),
])

mcqs("d-sql", [
 ("Which clause filters groups after aggregation?", "WHERE | HAVING | ORDER BY | GROUP BY", 1, "HAVING."),
 ("Which aggregate counts NULLs too?", "COUNT(col) | COUNT(*) | SUM | AVG", 1, "COUNT(*) counts rows."),
 ("Which statement removes all rows but keeps the table and is DDL?", "DELETE | TRUNCATE | DROP | REMOVE", 1, "TRUNCATE."),
 ("Correct test for NULL:", "col = NULL | col IS NULL | col == NULL | col EQUALS NULL", 1, "Comparisons with NULL yield unknown."),
 ("A view is a:", "Physical table | Virtual table | Index | Trigger", 1, "Stored query; materialized views store data."),
 ("Trigger model is often described as:", "ACID | ECA (Event-Condition-Action) | CRUD | MVC", 1, "Event–Condition–Action."),
 ("Which trigger type is used on views?", "BEFORE | AFTER | INSTEAD OF | FOR", 2, "INSTEAD OF triggers."),
 ("In embedded SQL, rows from a multi-row query are processed using a:", "Trigger | Cursor | View | Index", 1, "DECLARE, OPEN, FETCH, CLOSE."),
 ("Logical order of SQL evaluation:", "SELECT→FROM→WHERE | FROM→WHERE→GROUP BY→HAVING→SELECT→ORDER BY | WHERE→FROM→SELECT | FROM→SELECT→WHERE", 1, "FROM first, ORDER BY last."),
 ("Which constraint allows NULL but forbids duplicates (non-null)?", "PRIMARY KEY | UNIQUE | NOT NULL | CHECK", 1, "UNIQUE."),
 ("ON DELETE CASCADE means:", "Parent deletion blocked | Child rows deleted with parent | FK set to NULL | Nothing", 1, "Dependent rows are deleted."),
 ("Which operator returns rows of the first query not in the second?", "UNION | INTERSECT | MINUS/EXCEPT | JOIN", 2, "MINUS (Oracle) / EXCEPT (standard)."),
 ("‘LIKE ‘_a%’’ matches names whose:", "First letter is a | Second letter is a | Last letter is a | Contain a anywhere", 1, "_ is one character, % any sequence."),
 ("A correlated subquery is executed:", "Once | Once per outer row | Never | Only with joins", 1, "Depends on the outer row."),
 ("Stored procedures are invoked using:", "RUN | CALL / EXEC | START | DO", 1, "CALL (or EXEC)."),
 ("Which is TRUE about ROLLBACK?", "Undoes committed changes | Undoes uncommitted changes | Drops table | Saves changes", 1, "Only uncommitted work."),
])

mcqs("d-storage", [
 ("In a B+ tree, data pointers are stored in:", "Internal nodes only | Leaf nodes only | Both | Root only", 1, "Only leaves hold record pointers."),
 ("Leaf nodes of a B+ tree are linked to support:", "Insertion | Range queries | Deletion | Hashing", 1, "Sequential/range access."),
 ("A dense index has an entry for:", "Every block | Every search-key value / record | Every 10 records | The root only", 1, "Dense = every key value."),
 ("A sparse index requires the data file to be:", "Hashed | Sorted on the search key | Heap | Clustered on another key", 1, "Sparse indexes need ordering."),
 ("Best file organisation for equality search on key:", "Heap | Sequential | Hashing | Clustered", 2, "Hashing gives ~O(1) lookups."),
 ("Extendible hashing uses a:", "Directory that can double | Fixed bucket array | B-tree | Linked list only", 0, "Global/local depth with directory doubling."),
 ("Block size 1024 bytes, record 100 bytes (unspanned). Blocking factor:", "10 | 10.24 | 11 | 9", 0, "⌊1024/100⌋ = 10."),
 ("A secondary index is generally:", "Sparse | Dense | Clustered | Primary", 1, "Non-ordering field → dense."),
 ("All leaves of a B-tree are at:", "Different levels | Same level | Root level | Level 1", 1, "B-trees are balanced."),
 ("In a B+ tree internal node of order p, minimum pointers (non-root):", "p | ⌈p/2⌉ | p−1 | 2", 1, "⌈p/2⌉."),
 ("Primary index is defined on:", "Non-key unordered field | Ordering key field | Any field | Foreign key", 1, "Ordering key field of a sorted file."),
])

mcqs("d-query", [
 ("Heuristic optimisation says perform selection:", "Last | As early as possible | After joins | Never", 1, "Reduces intermediate results."),
 ("Which join algorithm needs both relations sorted on the join attribute?", "Nested loop | Hash join | Sort-merge join | Index join", 2, "Sort-merge."),
 ("Hash join is applicable for:", "Equi-joins | Theta joins with < | Cross join | Outer joins only", 0, "Equality conditions only."),
 ("In a query tree, leaf nodes are:", "Operators | Relations | Conditions | Results", 1, "Base relations."),
 ("Cost-based optimisers use:", "Catalogue statistics | Only heuristics | Random plans | User hints only", 0, "Cardinalities, distinct values, histograms."),
 ("σ followed by × is replaced by a:", "Union | Join | Projection | Division", 1, "Join is cheaper."),
 ("Main cost measure in query processing is usually:", "CPU cycles | Number of disk block transfers | Network packets | Memory", 1, "Disk I/O dominates."),
])

mcqs("d-txn", [
 ("Atomicity is ensured by the:", "Concurrency control | Recovery manager | Query optimiser | DBA", 1, "Undo via logs."),
 ("Isolation is ensured by:", "Recovery manager | Concurrency control | Application programmer | Buffer manager", 1, "Concurrency control."),
 ("A schedule is conflict serializable iff its precedence graph is:", "Connected | Acyclic | Complete | Bipartite", 1, "No cycles."),
 ("Reading uncommitted data is called:", "Lost update | Dirty read | Phantom | Unrepeatable read", 1, "Dirty read (W-R conflict)."),
 ("Basic two-phase locking guarantees:", "Deadlock freedom | Conflict serializability | Cascadeless | Starvation freedom", 1, "Serializable, but deadlocks are possible."),
 ("Strict 2PL holds exclusive locks until:", "Lock point | Commit/abort | First read | Next transaction", 1, "Avoids cascading rollbacks."),
 ("In wait-die, if an older transaction requests a lock held by a younger one, the older:", "Dies | Waits | Wounds younger | Is restarted", 1, "Older waits; younger dies."),
 ("In wound-wait, an older transaction requesting a lock held by a younger one:", "Waits | Aborts (wounds) the younger | Dies | Gets a shared lock", 1, "Preemptive scheme."),
 ("Deadlock detection uses a:", "Precedence graph | Wait-for graph | ER graph | Query tree", 1, "Cycle in wait-for graph."),
 ("Which lock pair is compatible?", "S and X | X and X | S and S | X and S", 2, "Only shared–shared."),
 ("Deferred database modification needs:", "UNDO only | REDO only | Both UNDO and REDO | Neither", 1, "NO-UNDO/REDO."),
 ("Write-ahead logging means:", "Data written before log | Log record written to stable storage before data | No log | Logs after commit only", 1, "WAL rule."),
 ("Shadow paging does not require:", "Page table | Log | Disk | Buffer", 1, "Uses copy-on-write page tables instead of a log."),
 ("Thomas write rule is used in:", "2PL | Timestamp ordering | Validation | Wait-die", 1, "Ignores obsolete writes."),
 ("Checkpoints help to:", "Increase concurrency | Reduce recovery time | Prevent deadlock | Normalise data", 1, "Limit log scanning."),
 ("Every strict schedule is also:", "Non-recoverable | Cascadeless | Not serializable | Deadlocked", 1, "Strict ⊂ Cascadeless ⊂ Recoverable."),
 ("The ‘D’ in ACID ensures that committed changes:", "Can be undone | Survive failures | Are isolated | Are consistent", 1, "Durability."),
 ("Phantom read occurs due to:", "Updates | Inserts/deletes of rows matching a predicate | Dirty writes | Deadlocks", 1, "New rows appear in a re-run query."),
])

mcqs("d-adv", [
 ("Two-phase commit is used in:", "Centralised locking | Distributed transactions | Indexing | Normalisation", 1, "Atomic commit across sites."),
 ("OLAP operation that moves from detailed to summarised data:", "Drill-down | Roll-up | Slice | Pivot", 1, "Roll-up."),
 ("Star schema has a central:", "Dimension table | Fact table | View | Index", 1, "Fact table with dimension tables."),
 ("CAP theorem: C, A and P stand for Consistency, Availability and:", "Performance | Partition tolerance | Persistence | Parallelism", 1, "Partition tolerance."),
 ("MongoDB is a:", "Key-value store | Document store | Graph DB | Column store", 1, "Stores BSON documents."),
 ("Apriori algorithm finds:", "Clusters | Frequent itemsets / association rules | Decision trees | Indexes", 1, "Association rule mining."),
 ("‘Subject-oriented, integrated, time-variant, non-volatile’ defines a:", "Data mart | Data warehouse | OLTP system | Data lake", 1, "Inmon’s definition."),
 ("OID in an OODBMS stands for:", "Object Index Data | Object Identifier | Ordered ID | Object Interface Definition", 1, "Object identifier, system generated."),
 ("Horizontal fragmentation splits a relation by:", "Columns | Rows | Indexes | Keys", 1, "Subsets of tuples."),
])

ff("DBMS", """
DBMS = Database Management System
RDBMS = Relational Database Management System
SQL = Structured Query Language
DDL = Data Definition Language
DML = Data Manipulation Language
DCL = Data Control Language
TCL = Transaction Control Language
ACID = Atomicity, Consistency, Isolation, Durability
ER = Entity Relationship
BCNF = Boyce–Codd Normal Form
PJNF = Project-Join Normal Form
DKNF = Domain-Key Normal Form
FD = Functional Dependency
MVD = Multivalued Dependency
2PL = Two-Phase Locking
2PC = Two-Phase Commit
WAL = Write-Ahead Logging
ARIES = Algorithms for Recovery and Isolation Exploiting Semantics
OODBMS = Object-Oriented Database Management System
OQL = Object Query Language
ODMG = Object Data Management Group
OLAP = Online Analytical Processing
OLTP = Online Transaction Processing
ETL = Extract, Transform, Load
ODBC = Open Database Connectivity
JDBC = Java Database Connectivity
CODASYL = Conference on Data Systems Languages
DBA = Database Administrator
BASE = Basically Available, Soft state, Eventual consistency
CAP = Consistency, Availability, Partition tolerance
""")
