from lib import X

X("d-basics", """
Database | An organised collection of related data.
DBMS | Software that stores, retrieves, protects and manages databases (Oracle, MySQL, SQL Server).
Schema | The logical design/structure of a database (changes rarely).
Instance | The actual data stored at a particular moment (changes often).
Data independence | Ability to change one schema level without changing the level above.
Data model | Set of concepts for describing data, relationships and constraints (relational, hierarchical, network, object).
DBA | Database administrator — manages schema, security, backup and performance.
Data dictionary | Catalog of metadata: tables, columns, types, constraints, users.
""", r"""
**Example — schema vs instance.**
Schema: `STUDENT(roll INT, name VARCHAR(30), branch CHAR(3))`
Instance: (101, 'Asha', 'CSE'), (102, 'Ravi', 'ECE') — tomorrow it may have 500 rows; the schema stays the same.

**Example — three levels.**
- View level: a clerk sees only `roll, name`.
- Conceptual: `STUDENT(roll, name, branch, fee)`.
- Physical: stored as a B+ tree file on disk, 4 KB blocks.

**Example — command types.** `CREATE TABLE` (DDL) · `INSERT INTO` (DML) · `GRANT SELECT` (DCL) · `COMMIT` (TCL).
""", """
Definitions | Metadata is stored in? | Data dictionary/catalog.
Levels & independence | Which independence is harder to achieve? | Logical.
Command classification | TRUNCATE belongs to? | DDL; DELETE is DML.
Data models | Which model uses a tree? | Hierarchical (IMS).
File system vs DBMS | Which is NOT a problem of file systems? | Know the 7 classic problems.
""")

X("d-er", """
Entity | A real-world object with independent existence (Student, Course).
Entity set | Collection of similar entities (all students).
Attribute | Property of an entity (name, roll).
Key attribute | Attribute that uniquely identifies an entity (roll no).
Weak entity | Entity that cannot be identified by its own attributes; depends on an owner (Dependent of Employee).
Relationship | Association among entities (Student ENROLLS in Course).
Cardinality ratio | Max number of relationship instances an entity can take part in: 1:1, 1:N, M:N.
Participation | Total (every entity must participate, double line) or partial (single line).
""", r"""
**Example — attribute types for EMPLOYEE.**
- Simple: `emp_id` · Composite: `name (first, last)` · Multivalued: `phones` · Derived: `age` (from DOB).

**Example — mapping to tables.**
ER: STUDENT (roll, name) — M:N — COURSE (code, title), relationship attribute `grade`.
Tables: `STUDENT(roll PK, name)`, `COURSE(code PK, title)`, `ENROLL(roll FK, code FK, grade, PK(roll, code))` → **3 tables**.

**Example — weak entity.** EMPLOYEE(emp_id) has DEPENDENT(name, relation). Table: `DEPENDENT(emp_id FK, name, relation, PK(emp_id, name))`.
""", """
Symbol identification | A dashed ellipse represents? | Learn the notation table.
Minimum number of tables | Two strong entities with M:N need how many tables? | 1:1→1–2, 1:N→2, M:N→3.
Weak entity keys | A weak entity is identified by? | Owner’s PK + partial key.
Specialisation vs generalisation | Bottom-up combining of entities is? | Generalisation.
Cardinality reading | One department has many employees — ratio? | 1:N from department side.
""")

X("d-relational", """
Relation | A table with rows (tuples) and columns (attributes).
Degree / arity | Number of attributes (columns).
Cardinality | Number of tuples (rows).
Super key | Any attribute set that uniquely identifies tuples.
Candidate key | A minimal super key.
Foreign key | Attribute(s) referring to the primary key of another (or the same) relation.
Relational algebra | Procedural query language with operators σ, π, ∪, −, ×, ρ, ⋈, ÷.
Union compatibility | Same number of attributes with matching domains — needed for ∪, ∩, −.
""", r"""
**Example — operations on EMP(eid, name, dept, sal).**
- σ<sub>sal>50000</sub>(EMP) → rows with salary above 50,000.
- π<sub>name</sub>(EMP) → only names (duplicates removed).
- EMP ⋈ DEPT → combine on common column `dept`.

**Example — division.** “Students who have taken **all** courses”: π<sub>roll,code</sub>(ENROLL) ÷ π<sub>code</sub>(COURSE).

**Example — keys.** STUDENT(roll, email, name): candidate keys {roll}, {email}; PK = roll; alternate key = email; super keys include {roll, name}.

**Example — counts.** R has 5 rows × 3 cols, S has 4 rows × 2 cols → R × S has **20 rows, 5 columns**.
""", """
Terminology | Number of columns is called? | Degree; rows = cardinality.
Keys | Minimal super key is? / Count super keys | Candidate; 2ⁿ⁻¹ formula.
Algebra operator meaning | Which operator answers ‘for all’ queries? | Division.
Result size | R × S rows? Natural join columns? | Multiply rows, add columns.
Integrity constraints | A foreign key value must be? | Matching PK or NULL.
""")

X("d-norm", """
Functional dependency (FD) | X → Y: each X value is associated with exactly one Y value.
Closure (X⁺) | All attributes functionally determined by X.
Prime attribute | Attribute that belongs to some candidate key.
Partial dependency | Non-prime attribute depends on part of a composite key (violates 2NF).
Transitive dependency | X → Y → Z with Y not a key (violates 3NF).
Multivalued dependency (MVD) | X ↠ Y: a set of Y values for each X, independent of other attributes (4NF).
Lossless join | Joining decomposed tables gives back exactly the original relation.
Dependency preservation | All original FDs can be checked without joining the decomposed tables.
""", r"""
**Example — normalising step by step.**
`ORDER(order_id, item_id, cust_name, item_name, qty)` with key (order_id, item_id):
- order_id → cust_name (partial) and item_id → item_name (partial) ⇒ **not 2NF**.
- 2NF split: `ORDERS(order_id, cust_name)`, `ITEMS(item_id, item_name)`, `ORDER_LINE(order_id, item_id, qty)`.

**Example — 3NF.** `EMP(eid, dept, dept_head)` with eid → dept, dept → dept_head ⇒ transitive.
Split: `EMP(eid, dept)`, `DEPT(dept, dept_head)`.

**Example — find key.** R(A,B,C,D), F = {A→B, B→C, C→D}: A⁺ = ABCD ⇒ **A** is the key.

**Example — BCNF violation.** R(Student, Course, Teacher): {Student, Course} → Teacher, Teacher → Course. Teacher is not a super key ⇒ 3NF but **not BCNF**.
""", """
Find candidate key | R(ABCDE), F = {...}: which is a key? | Start with attributes not on any RHS.
Closure | Compute B⁺ | Keep applying FDs until no change.
Highest normal form | Given key and FDs, highest NF? | Check 2NF → 3NF → BCNF in order.
Decomposition properties | Is the decomposition lossless? | Common attributes must be a key of one part.
Armstrong’s axioms | A→B and B→C gives A→C by? | Transitivity.
Which NF removes what | 4NF removes? | MVD; 5NF join dependency.
""")

X("d-sql", """
Query | A request for data written in SQL (SELECT …).
Aggregate function | Computes one value from many rows: COUNT, SUM, AVG, MIN, MAX.
Join | Combining rows of two tables on a condition.
Subquery | A SELECT nested inside another statement.
View | Named virtual table defined by a query.
Stored procedure | Named, precompiled block of SQL/PL code stored in the database and called with CALL/EXEC.
Trigger | Code that runs automatically on an event (INSERT/UPDATE/DELETE) on a table.
Cursor | Pointer used to process a multi-row query result one row at a time.
""", r"""
**Example tables:** `EMP(eid, name, dept, sal)`, `DEPT(dept, dname, city)`.

```sql
-- 1. Departments with more than 5 employees
SELECT dept, COUNT(*) FROM EMP GROUP BY dept HAVING COUNT(*) > 5;

-- 2. Employees earning above their department average (correlated)
SELECT name FROM EMP e
WHERE sal > (SELECT AVG(sal) FROM EMP WHERE dept = e.dept);

-- 3. Second highest salary
SELECT MAX(sal) FROM EMP WHERE sal < (SELECT MAX(sal) FROM EMP);

-- 4. Employees with their department city (join)
SELECT e.name, d.city FROM EMP e JOIN DEPT d ON e.dept = d.dept;

-- 5. Departments with no employees (outer join)
SELECT d.dname FROM DEPT d LEFT JOIN EMP e ON d.dept = e.dept WHERE e.eid IS NULL;
```
""", """
Output of a query | What does this query return? | Trace FROM → WHERE → GROUP BY → HAVING → SELECT.
Clause purpose | Which clause filters groups? | HAVING vs WHERE.
Command type & behaviour | DELETE vs TRUNCATE vs DROP | Rollback, WHERE, structure.
NULL handling | Result of NULL = NULL? / COUNT(col) | Unknown; aggregates skip NULLs.
Triggers, views, procedures | Which trigger works on views? | INSTEAD OF.
Correct syntax | Which INSERT/ALTER statement is valid? | Know the exact keywords.
""")

X("d-storage", """
Block (page) | Unit of transfer between disk and memory.
Blocking factor | Records per block = ⌊block size / record size⌋.
Index | Auxiliary structure that speeds up search on a key.
Dense index | Index entry for every search-key value.
Sparse index | Index entries for only some values (one per block); needs a sorted file.
Clustered index | Data file physically ordered on the index key.
B+ tree | Balanced multi-way search tree with all data pointers in linked leaves.
Hashing | Computing the storage address directly from the key.
""", r"""
**Example — blocks.** 30,000 records of 100 bytes, block = 1,024 bytes → bfr = 10 → **3,000 blocks**. Binary search ≈ ⌈log₂ 3000⌉ = **12** block accesses.

**Example — primary index.** The 3,000-block file sorted on `roll` gets one index entry per block → 3,000 entries of 15 bytes → bfr 68 → **45** index blocks → search = ⌈log₂ 45⌉ + 1 = **7** accesses.

**Example — B+ tree insert (leaf max 3 keys).** Insert 5, 15, 25, 35:
[5 15 25] full → insert 35 → split into [5 15] and [25 35], copy **25** up to the parent.
""", """
Block / index calculations | Number of blocks or accesses? | bfr = ⌊B/R⌋; blocks = ⌈r/bfr⌉.
B vs B+ tree | Where are data pointers in a B+ tree? | Only leaves; leaves linked.
Order / min–max keys | Minimum children of a node of order p? | ⌈p/2⌉.
Index types | Secondary index is dense or sparse? | Dense.
File organisation choice | Best for equality search? / range search? | Hash / B+ tree.
""")

X("d-query", """
Query processing | Steps that turn an SQL query into results: parsing, translation, optimisation, evaluation.
Query optimisation | Choosing the cheapest of many equivalent execution plans.
Query tree | Tree with relations as leaves and algebra operators as internal nodes.
Heuristic optimisation | Rule-based rewriting (push selections/projections down).
Cost-based optimisation | Uses statistics to estimate the cost (mainly disk I/O) of plans.
Selectivity | Fraction of tuples satisfying a condition.
""", r"""
**Example — push selection down.**
Query: names of employees in ‘Jaipur’ departments.
Naive: σ<sub>city='Jaipur'</sub>(EMP ⋈ DEPT) — joins everything first.
Better: EMP ⋈ σ<sub>city='Jaipur'</sub>(DEPT) — join only the few Jaipur departments.

**Example — nested loop cost.** EMP: 1,000 blocks; DEPT: 50 blocks; memory 3 buffers.
Block nested loop with DEPT outer: 50 + 50 × 1000 = **50,050** block reads. With EMP outer: 1000 + 1000 × 50 = 51,000. Put the **smaller relation outside**.
""", """
Heuristic rules | Which operation should be done first? | Selection, then projection.
Join algorithm choice | Which join needs sorted input? / works only for equality? | Sort-merge / hash join.
Cost measure | Main cost in query processing? | Disk block transfers.
Equivalence rules | σc1∧c2(R) equals? | Cascade of σ.
Plan reading | In a query tree, what are the leaves? | Relations.
""")

X("d-txn", """
Transaction | A logical unit of work that must be completed fully or not at all.
Schedule | Order in which operations of concurrent transactions are executed.
Serial schedule | Transactions run one after another without interleaving.
Conflict serializable | Can be turned into a serial schedule by swapping non-conflicting operations.
Lock | Permission to read (shared, S) or write (exclusive, X) a data item.
Deadlock | Two or more transactions wait forever for each other’s locks.
Log | Record of every change (old & new value) used for recovery.
Checkpoint | Point where the DBMS flushes buffers and records active transactions to shorten recovery.
""", r"""
**Example — precedence graph.**
S: R1(A) W2(A) R2(B) W1(B)
Conflicts: R1(A) before W2(A) → **T1 → T2**; R2(B) before W1(B) → **T2 → T1**. Cycle ⇒ **not conflict serializable**.

**Example — 2PL.**
T1: lock-X(A) · read A · write A · lock-X(B) · *unlock(A)* · read B · write B · unlock(B)
All locks acquired before the first unlock → obeys 2PL (lock point after lock-X(B)).

**Example — recovery.** Log: <T1 start> <T1,A,10,20> <T1 commit> <T2 start> <T2,B,5,8> — crash.
With immediate update: **redo T1** (committed), **undo T2** (B back to 5).
""", """
Serializability check | Is this schedule conflict serializable? | Draw the precedence graph; look for a cycle.
ACID mapping | Which component ensures atomicity? | Recovery manager.
Concurrency problems | Reading uncommitted data is? | Dirty read.
Locking protocols | What does strict 2PL guarantee? | Cascadeless schedules.
Deadlock schemes | Wait-die vs wound-wait — what happens to the older transaction? | Old waits (wait-die), old wounds (wound-wait).
Recovery | Which transactions are redone/undone after a crash? | Committed redo, uncommitted undo.
""")

X("d-adv", """
OODBMS | Database that stores objects with identity, classes and inheritance.
Distributed database | One logical database spread across several sites connected by a network.
Fragmentation | Splitting a relation into pieces (horizontal = rows, vertical = columns).
Replication | Keeping copies of data at multiple sites.
Data warehouse | Subject-oriented, integrated, time-variant, non-volatile store for analysis.
OLAP | Online analytical processing — multidimensional analysis (roll-up, drill-down, slice, dice, pivot).
Data mining | Discovering patterns (association, classification, clustering) in large data.
NoSQL | Non-relational databases: key-value, document, column-family, graph.
""", r"""
**Example — fragmentation.** EMP(eid, name, city, sal):
- Horizontal: EMP_JPR = σ<sub>city='Jaipur'</sub>(EMP), EMP_JDH = σ<sub>city='Jodhpur'</sub>(EMP).
- Vertical: EMP1(eid, name), EMP2(eid, sal) — each keeps the key so they can be rejoined.

**Example — OLAP on a sales cube (product × city × month).**
Roll-up month → quarter; drill-down quarter → month; slice: city = Jaipur; dice: city ∈ {Jaipur, Kota} and quarter = Q1; pivot: swap rows and columns.

**Example — association rule.** {bread} → {butter}, support 20%, confidence 60%: bread & butter appear together in 20% of bills; 60% of bills with bread also have butter.
""", """
2PC | Two-phase commit is used for? | Atomic commit across sites.
Fragmentation types | Splitting by rows is? | Horizontal.
Warehouse features | Data in a warehouse is typically? | Non-volatile, historical, summarised.
OLAP operations | Moving from detail to summary is? | Roll-up.
NoSQL / CAP | MongoDB is which type? | Document store.
""")

X("n-basics", """
Computer network | Interconnected devices that share data and resources.
Protocol | Set of rules governing communication (syntax, semantics, timing).
Topology | Physical or logical layout of a network (bus, star, ring, mesh, tree).
OSI model | ISO’s 7-layer reference model for network communication.
Encapsulation | Each layer adds its own header (and trailer) to data passed down.
PDU | Protocol data unit: bits, frame, packet, segment, data (bottom to top).
Bandwidth | Capacity of a link; for digital links measured in bits per second.
Transmission mode | Simplex, half duplex or full duplex direction of flow.
""", r"""
**Example — which layer?**
- Choosing a route through routers → **network**.
- Retransmitting a lost segment → **transport**.
- Converting ASCII ↔ EBCDIC, encrypting → **presentation**.
- Detecting a corrupted frame with CRC → **data link**.

**Example — mesh cables.** 8 devices in full mesh → 8 × 7 / 2 = **28** links; each device needs **7** ports.

**Example — encapsulation of an HTTP request.** HTTP data → TCP segment (+ports) → IP packet (+IP addresses) → Ethernet frame (+MAC addresses, FCS) → bits.
""", """
Layer function | Which layer handles end-to-end delivery? | Memorise one keyword per layer.
Device ↔ layer | Router works at which layer? | Hub 1, switch 2, router 3.
PDU names | Data unit of transport layer? | Segment.
Topology calculations | Links in a mesh of n nodes? | n(n−1)/2.
TCP/IP vs OSI | Which OSI layers map to TCP/IP application layer? | 5, 6, 7.
""")

X("n-physical", """
Signal | Electromagnetic representation of data (analog or digital).
Bit rate / baud rate | Bits per second / signal elements per second.
Attenuation | Loss of signal strength over distance.
Noise | Unwanted signal added during transmission (thermal, crosstalk, impulse).
Channel capacity | Maximum data rate a channel can carry (Nyquist, Shannon).
Multiplexing | Sharing one link among many signals (FDM, TDM, WDM).
Circuit switching | Dedicated path reserved for the whole call.
Packet switching | Data split into packets routed independently or along a virtual circuit.
""", r"""
**Example — Shannon.** B = 4,000 Hz, SNR = 15 → C = 4000 × log₂16 = **16,000 bps**.

**Example — Nyquist.** B = 3,000 Hz, 8 levels → C = 2 × 3000 × 3 = **18,000 bps**.

**Example — dB.** SNR 30 dB → 10 log₁₀(S/N) = 30 → S/N = **1000**.

**Example — delay.** 1,500-byte frame on 10 Mbps: 12,000 bits / 10⁷ = **1.2 ms** transmission; 2,000 km at 2×10⁸ m/s = **10 ms** propagation.

**Example — Manchester for 1 0 1:** in the IEEE 802.3 convention 1 = low→high and 0 = high→low (the older G. E. Thomas convention is the reverse) — either way there is a transition in the middle of every bit, which gives the receiver its clock.
""", """
Capacity calculations | Shannon / Nyquist capacity? | log₂(1+SNR); 2B log₂L.
dB conversion | SNR 1000 in dB? | 10 log₁₀.
Delay calculations | Transmission vs propagation delay? | L/R vs d/v.
Media properties | Which medium uses total internal reflection? | Optical fibre.
Switching | Telephone network uses? / ATM uses? | Circuit / virtual-circuit cells.
Encoding & modulation | QAM combines? | ASK + PSK.
""")

X("n-datalink", """
Framing | Dividing a bit stream into frames with clear boundaries.
Bit stuffing | Inserting a 0 after five consecutive 1s so data never looks like the flag 01111110.
Error detection | Finding that bits were corrupted (parity, checksum, CRC).
Error correction | Fixing errors at the receiver (Hamming code).
Hamming distance | Number of bit positions in which two codewords differ.
Flow control | Stopping a fast sender from overwhelming a slow receiver.
ARQ | Automatic Repeat reQuest — retransmission using ACKs and timeouts.
Sliding window | Sender may have several unacknowledged frames up to a window size.
""", r"""
**Example — bit stuffing.** Data 0111111111 → after five 1s insert 0: **011111 0 1111** → 01111101111.

**Example — Hamming bits.** 4 data bits need r with 2ʳ ≥ 4 + r + 1 → r = **3** (7-bit Hamming(7,4) code).

**Example — Go-Back-N.** Window 4, frames 0–3 sent, frame 1 lost: receiver discards 2 and 3; sender resends **1, 2, 3**.

**Example — efficiency.** Tt = 1 ms, Tp = 2 ms → a = 2 → stop-and-wait efficiency = 1/(1 + 4) = **20%**. A window of 5 gives 5/5 = **100%**.
""", """
CRC remainder | Data and generator given — CRC? | Append r zeros; XOR division.
Hamming bits / distance | Parity bits for 7 data bits? / errors corrected with d = 5? | 2ʳ ≥ m + r + 1; ⌊(d−1)/2⌋.
Window sizes | Max window in GBN / SR with m-bit numbers? | 2ᵐ − 1 / 2ᵐ⁻¹.
Efficiency | Stop-and-wait efficiency for a = 1.5? | 1/(1 + 2a).
Stuffing & framing | Result after bit stuffing? | Insert 0 after five 1s.
Protocol facts | HDLC frame types? PPP sub-protocols? | I/S/U; LCP, NCP, PAP/CHAP.
""")

X("n-mac", """
Multiple access | Rules for sharing one broadcast channel among many stations.
ALOHA | Random access — send whenever ready; pure or slotted.
CSMA | Carrier Sense Multiple Access — listen before sending.
CSMA/CD | Adds collision detection and jam/backoff (wired Ethernet).
CSMA/CA | Adds collision avoidance with IFS, backoff and RTS/CTS (Wi-Fi).
Token passing | Only the station holding the token may transmit.
Collision domain | Part of a network where frames can collide.
Broadcast domain | Part of a network reached by a broadcast frame.
""", r"""
**Example — ALOHA throughput.** Pure ALOHA S = G·e⁻²ᴳ, max at G = 0.5 → **18.4%**. Slotted S = G·e⁻ᴳ, max at G = 1 → **36.8%**. On a 100 kbps channel, slotted ALOHA can carry at most ≈ **36.8 kbps** of useful data.

**Example — minimum frame.** 10 Mbps, 2.5 km cable, 2×10⁸ m/s: Tp = 12.5 µs → L ≥ 2 × 12.5 µs × 10⁷ = **250 bits**.

**Example — domains.** 3 hubs each with 4 PCs, joined by one switch: **3** collision domains, **1** broadcast domain. Replace the switch with a router: 3 broadcast domains.
""", """
Throughput | Maximum efficiency of slotted ALOHA? | 1/e ≈ 36.8%.
Which method where | Wi-Fi uses? Ethernet uses? | CSMA/CA vs CSMA/CD.
Minimum frame size | For given rate, length and speed? | L = 2·Tp·R.
Ethernet facts | Min/max frame, MAC length? | 64/1518 bytes; 48 bits.
Domains | How many collision/broadcast domains? | Switch splits collisions, router splits broadcasts.
IEEE numbers | 802.11 is? 802.5 is? | Wi-Fi / Token Ring.
""")

X("n-network", """
IP address | 32-bit (IPv4) or 128-bit (IPv6) logical address of an interface.
Subnet mask | Marks network bits (1s) and host bits (0s).
CIDR | Classless notation a.b.c.d/n where n = network bits.
Subnetting | Dividing a network into smaller networks by borrowing host bits.
Routing | Choosing paths for packets; routers keep routing tables.
Distance vector | Routers share their whole tables with neighbours (RIP, Bellman-Ford).
Link state | Routers flood link information and run Dijkstra (OSPF).
NAT | Translating private addresses to a public address.
""", r"""
**Example — subnet a /24 into 8 subnets.** 192.168.5.0/24, borrow 3 bits → **/27**, mask 255.255.255.224, block 32.
Subnets: .0, .32, .64, .96, .128, .160, .192, .224 · hosts per subnet = 2⁵ − 2 = **30**.
Subnet .64 → hosts .65–.94, broadcast **.95**.

**Example — which subnet?** 10.1.1.200/26 → block 64 → subnets .0, .64, .128, .192 → belongs to **10.1.1.192/26**, broadcast 10.1.1.255.

**Example — fragmentation.** 4,000-byte datagram (20-byte header) over MTU 1,500: data per fragment = 1,480 → fragments of 1,480, 1,480, 1,020 data bytes; offsets **0, 185, 370**.
""", """
Subnet calculations | Network / broadcast / hosts for 172.16.45.14/20? | AND with mask; block size.
Class & private ranges | Which address is private? | 10/8, 172.16/12, 192.168/16.
Routing protocols | RIP metric? OSPF algorithm? BGP type? | Hop count / Dijkstra / path vector.
Header fields | Fragment offset unit? TTL purpose? | 8 bytes; loop prevention.
Supporting protocols | ARP maps? ICMP used by? | IP→MAC; ping/traceroute.
IPv6 | Address length? Header size? | 128 bits; 40 bytes.
""")

X("n-transport", """
Port number | 16-bit number identifying a process on a host.
Socket | IP address + port number — one end of a connection.
Connection-oriented | A connection is set up before data transfer (TCP).
Connectionless | Each message sent independently, no setup (UDP).
Sequence number | Byte number of the first data byte in a TCP segment.
Congestion window (cwnd) | Sender-side limit based on network congestion.
Receive window (rwnd) | Receiver-advertised free buffer space (flow control).
MSS | Maximum segment size of TCP data.
""", r"""
**Example — handshake numbers.** Client ISN = 1000, server ISN = 5000:
SYN(seq 1000) → SYN-ACK(seq 5000, ack 1001) → ACK(seq 1001, ack 5001).

**Example — slow start.** ssthresh = 16 MSS, start cwnd = 1: RTT1 1 → 2 → 4 → 8 → 16 (reaches threshold) → then +1 per RTT: 17, 18 …
On timeout at cwnd 20 (Tahoe): ssthresh = 10, cwnd = 1.

**Example — sequence numbers.** A segment carries bytes 2001–3000 → seq = 2001; the receiver replies ack = **3001**.
""", """
TCP vs UDP | Which protocol has an 8-byte header? | UDP.
Handshake & teardown | Ack number in SYN-ACK? | Client seq + 1.
Congestion control | cwnd after timeout? growth in slow start? | Halve ssthresh, cwnd 1; exponential.
Flow control | Which field? | Window size (rwnd).
Ports | Well-known range? Max port? | 0–1023; 65535.
Applications | Which protocol uses UDP? | DNS, DHCP, SNMP, TFTP.
""")

X("n-app", """
DNS | Distributed system that maps domain names to IP addresses.
Resolver | Client-side DNS component that sends queries.
Recursive query | Server returns the final answer, doing the lookups itself.
Iterative query | Server returns a referral to the next server.
HTTP | Stateless request–response protocol of the Web.
SMTP | Protocol to send and relay email (push).
POP3 / IMAP | Protocols to retrieve email (pull); IMAP keeps mail on the server.
FTP | File transfer with separate control (21) and data (20) connections.
""", r"""
**Example — DNS hierarchy for www.rpsc.rajasthan.gov.in:** root (.) → TLD **in** → **gov.in** → **rajasthan.gov.in** → host **www**.

**Example — email path.** Ravi (Outlook) —SMTP→ his mail server —SMTP→ Sita’s mail server —IMAP/POP3→ Sita’s phone.

**Example — HTTP request.**
```
GET /index.html HTTP/1.1
Host: rpsc.rajasthan.gov.in
```
Response: `HTTP/1.1 200 OK` with headers and the page; `404 Not Found` if missing; `301 Moved Permanently` to redirect.
""", """
Port numbers | Port of SMTP / HTTPS / DNS? | Learn the port table.
DNS records | Which record maps to IPv6? | AAAA; MX for mail.
Push vs pull | Which protocol sends mail? | SMTP.
HTTP status codes | 403 vs 404 vs 500? | 4xx client, 5xx server.
Transport used | TFTP uses UDP or TCP? | UDP 69.
""")

X("n-security", """
Confidentiality | Only authorised parties can read data (encryption).
Integrity | Data is not altered undetected (hash, MAC).
Availability | Service is accessible when needed (anti-DoS, redundancy).
Symmetric key cryptography | Same secret key to encrypt and decrypt (AES, DES).
Asymmetric (public key) cryptography | Key pair: public key encrypts/verifies, private key decrypts/signs (RSA).
Digital signature | Hash of a message encrypted with the sender’s private key.
Firewall | Device/software that filters traffic between networks by rules.
IDS / IPS | Intrusion detection (alerts) / intrusion prevention (blocks inline).
""", r"""
**Example — who uses which key?**
- Sita wants only Ravi to read: encrypt with **Ravi’s public key**; Ravi decrypts with his private key.
- Sita signs a message: hash it, encrypt the hash with **Sita’s private key**; anyone verifies with Sita’s public key.

**Example — RSA toy.** p = 3, q = 11 → n = 33, φ = 20, choose e = 3, d = 7 (3 × 7 = 21 ≡ 1 mod 20). Encrypt m = 4: 4³ mod 33 = 64 mod 33 = **31**. Decrypt: 31⁷ mod 33 = **4** ✓.

**Example — firewall rule.** `ALLOW TCP from any to 10.0.0.5 port 443; DENY all` → only HTTPS to the web server passes.

**Example — keys needed.** 10 users: symmetric pairwise keys = 10 × 9 / 2 = **45**; public-key pairs = **10** (20 keys).
""", """
Key usage | Which key creates a digital signature? | Sender’s private key.
Algorithm facts | DES key length? SHA-1 output? | 56 bits; 160 bits.
Firewall types | Which works at the application layer? | Proxy / application gateway.
IDS vs IPS | Which sits inline and blocks? | IPS.
Malware & attacks | Self-replicating over networks without a host? | Worm.
Key counting | Symmetric keys for n users? | n(n−1)/2.
""")

X("n-mgmt", """
Network management | Monitoring and controlling network devices and services.
SNMP | Simple Network Management Protocol (manager ↔ agent over UDP 161/162).
Agent | Software on a managed device that answers SNMP requests.
MIB | Management Information Base — tree of managed objects named by OIDs.
Trap | Unsolicited alert sent by an agent to the manager.
FCAPS | Fault, Configuration, Accounting, Performance, Security management.
""", r"""
**Example — SNMP exchange.**
Manager → agent: `GetRequest 1.3.6.1.2.1.1.5.0` (sysName) · Agent → manager: `Response "core-router-1"`.
Link goes down → agent sends `Trap linkDown` to UDP 162.

**Example — FCAPS mapping.** Router failure alarm → **Fault**; pushing a new VLAN config → **Configuration**; bandwidth bill per department → **Accounting**; latency graphs → **Performance**; password policy and ACLs → **Security**.

**Example — tools.** `ping 8.8.8.8` (reachability), `tracert rpsc.rajasthan.gov.in` (path), `nslookup` (DNS), `netstat -an` (open ports).
""", """
SNMP components | Database of managed objects? | MIB.
SNMP messages | Unsolicited agent message? | Trap.
Ports & versions | SNMP agent port? Secure version? | 161; v3.
FCAPS | Billing usage belongs to? | Accounting.
Tools | Which command shows the route? | traceroute/tracert.
Wireless facts | Wi-Fi 6 is? Bluetooth slaves? | 802.11ax; 7 active.
""")

X("n-bridge", """
Bridge | Layer-2 device that connects LAN segments and filters frames by MAC address.
Learning bridge | Builds its MAC table from source addresses of incoming frames.
Broadcast storm | Endless circulation of broadcast frames caused by a loop.
Spanning tree | Loop-free subset of links that still connects every switch.
Root bridge | Reference bridge of STP — the one with the lowest Bridge ID.
BPDU | Bridge Protocol Data Unit — STP control message.
VLAN | Logical LAN that forms its own broadcast domain on shared switches.
Trunk | Link carrying several VLANs using 802.1Q tags.
""", r"""
**Example — root election.** Switch A (priority 32768, MAC …:0A), B (32768, …:05), C (4096, …:FF).
Lowest Bridge ID = lowest priority first → **C** is root (even though its MAC is highest).

**Example — learning.** PC1 (port 1) sends to PC3: table learns PC1 → port 1; PC3 unknown → flood. PC3 replies on port 3: table learns PC3 → port 3; frame forwarded only to port 1.

**Example — VLAN.** Accounts (VLAN 10) and HR (VLAN 20) on one switch: a broadcast in VLAN 10 never reaches HR; Accounts → HR traffic must go through a router.
""", """
STP purpose & standard | Why is STP needed? Which IEEE standard? | Prevent loops; 802.1D.
Root bridge election | Which switch becomes root? | Lowest priority, then lowest MAC.
Port states | In which state are MACs learned but frames not forwarded? | Learning.
Bridge behaviour | What happens to a frame for an unknown MAC? | Flood.
VLAN facts | VLAN ID bits? Inter-VLAN traffic needs? | 12 bits; router/L3 switch.
""")
