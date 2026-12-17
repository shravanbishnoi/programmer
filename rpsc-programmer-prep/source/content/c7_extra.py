from lib import *

# ---------------- New topics filling syllabus gaps ----------------

topic("reason", "r-analogy", "Analogy, classification & alphanumeric puzzles", r"""
## Analogy
Find the relationship in the first pair and apply it to the second.
- Word analogy types: synonym, antonym, part–whole (petal : flower), tool–worker (pen : writer), product–raw material (bread : flour), cause–effect, individual–group (cow : herd).
- Number analogy: check square/cube, ×k, ±k, digit sum. `4 : 16 :: 6 : 36` (square).
- Letter analogy: count the shift of each letter. `ACE : BDF :: GIK : HJL` (+1 each).

## Classification (odd one out)
All but one share a property. Check in order: category, prime/composite, even/odd, square/cube, divisibility, vowel/consonant, letter gap.

```steps
Odd one out: 121, 144, 169, 196, 210
121 = 11², 144 = 12², 169 = 13², 196 = 14²
210 is not a perfect square
Answer: 210
```

## Alphanumeric series
A long string of letters, digits and symbols; questions ask “how many digits are immediately followed by a symbol” etc.
- Underline the target type first, then scan **once** left → right.
- “Xth from the left” → count; “Xth to the right of the Yth from the left” → add.

## Mathematical operations (symbol substitution)
If ‘+’ means ‘×’, ‘×’ means ‘−’ … rewrite the expression first, then apply **BODMAS**.

```steps
If + means ×, − means ÷, × means +, ÷ means −: find 8 + 6 − 3 × 4 ÷ 2
Rewrite: 8 × 6 ÷ 3 + 4 − 2
BODMAS: 48 ÷ 3 = 16
16 + 4 − 2 = 18
```

## Inequalities (coded)
`A ≥ B > C` ⇒ A > C is **true**. `A ≥ B ≤ C` ⇒ no relation between A and C. Combine only when signs point the same way.
""")

topic("cn", "n-bridge", "Bridges, spanning tree & VLANs", r"""
## Bridges & switches (data link layer)
- A **transparent learning bridge** builds its forwarding table from **source MAC addresses** of incoming frames.
- Unknown destination → **flood** to all ports except the incoming one. Known → forward. Same segment → filter (drop).
- Bridges/switches separate **collision domains** but forward broadcasts.

## Why a spanning tree?
Redundant links make loops. Ethernet frames have no TTL, so a loop causes a **broadcast storm**, duplicate frames and MAC-table instability.

## Spanning Tree Protocol (IEEE 802.1D)
```steps
1. Elect the ROOT BRIDGE — lowest Bridge ID (priority 32768 default + MAC address); lowest wins
2. Each non-root bridge picks a ROOT PORT — the port with the lowest path cost to the root
3. Each segment picks a DESIGNATED PORT — the bridge port with the lowest cost to the root on that segment
4. All other ports are BLOCKED — the topology becomes a loop-free tree
5. Bridges exchange BPDUs (Bridge Protocol Data Units) every 2 s (hello time) to maintain the tree
```

| STP port state | Forwards data? | Learns MACs? |
|---|---|---|
| Blocking | ✘ | ✘ |
| Listening | ✘ | ✘ |
| Learning | ✘ | ✔ |
| Forwarding | ✔ | ✔ |
| Disabled | ✘ | ✘ |

Classic STP takes ~30–50 s to converge (max age 20 s + 2 × forward delay 15 s). **RSTP (802.1w)** converges in a few seconds. Path costs (revised): 10 Mbps = 100, 100 Mbps = 19, 1 Gbps = 4.

```mermaid
flowchart TB
  R["Root bridge (lowest Bridge ID)"] --- A["Switch A — root port"]
  R --- B["Switch B — root port"]
  A -.-|"blocked port (no loop)"| B
```

## Spanning tree in routing
**Reverse path forwarding** and multicast routing build a spanning tree (shortest-path tree or shared/core-based tree) so each packet reaches every router once. Link-state routing (Dijkstra) produces a shortest-path tree; a **minimum spanning tree** (Prim/Kruskal) connects all nodes with least total cost.

## VLANs
- Logical LANs on one switch; each VLAN is a separate **broadcast domain**.
- **Access port** carries one VLAN untagged; **trunk port** carries many VLANs with **802.1Q tags** (4-byte tag, 12-bit VLAN ID → 4094 usable VLANs).
- Traffic between VLANs needs a **router or layer-3 switch** (inter-VLAN routing).
""")

topic("sad", "s-coding", "Coding, documentation & procedural design", r"""
## Procedural (structured) design
- Built from three constructs only: **sequence, selection (if/case), repetition (loop)** — Böhm–Jacopini theorem.
- Avoid unrestricted `goto` (Dijkstra, *Go To Statement Considered Harmful*, 1968).
- Represented with **flowcharts, Nassi–Shneiderman (N-S) charts, pseudocode, PDL**.
- **Transform analysis** (DFD with input → transform → output flow) and **transaction analysis** (one input triggers one of many paths) map DFDs to structure charts.

## Coding standards
| Practice | Why |
|---|---|
| Meaningful names, consistent case | readability |
| One entry, one exit per module | structured |
| Limit module size (~50–100 lines) | understandability |
| Comment *why*, not *what* | maintenance |
| No magic numbers — named constants | change safety |
| Indentation & layout rules | review speed |
| Avoid global variables | low coupling |

**Code review techniques**: desk check, peer review, **walkthrough** (author leads, informal), **inspection** (Fagan; moderator, formal checklist, defect log — most formal).

## Documentation
| Type | Audience | Examples |
|---|---|---|
| **System / technical** | developers, maintainers | SRS, design documents, DFDs, data dictionary, program listings, test plans |
| **User** | end users | user manual, tutorials, online help, quick reference |
| **Operations** | computer operators | run book, backup/restore schedules, job control |
| Internal (in code) | programmers | comments, headers |
| External | everyone else | manuals, reports |

Good documentation is **complete, consistent, up to date, and easy to find**. Missing documentation is the biggest cause of high maintenance cost.

## Software reuse & CASE tools
- **Upper CASE**: analysis & design (DFD, ER drawing). **Lower CASE**: code generation, testing, debugging. **Integrated CASE (I-CASE)**: both.
- Reusable components reduce cost and defects.
""")

topic("prog", "p-arrays", "Arrays, strings & Vector in depth", r"""
## One-dimensional arrays
```java
int[] a = new int[5];            // {0,0,0,0,0}
int[] b = {10, 20, 30};          // initializer
int c[] = new int[]{1, 2, 3};    // also legal
System.out.println(b.length);    // 3
```
- Index from **0** to length − 1; out of range → `ArrayIndexOutOfBoundsException` at **run time**.
- Arrays are **objects** on the heap; the variable holds a reference.
- Default values: 0, 0.0, false, '\u0000', null (for object arrays).

## Multidimensional arrays
```java
int[][] m = new int[3][4];       // 3 rows, 4 columns
int[][] jag = new int[3][];      // jagged: rows created later
jag[0] = new int[2];
jag[1] = new int[5];
for (int i = 0; i < m.length; i++)          // rows
    for (int j = 0; j < m[i].length; j++)   // columns of row i
        m[i][j] = i * j;
```
Java has **arrays of arrays**, so rows can differ in length (jagged arrays).

## Arrays of strings
```java
String[] names = {"Asha", "Ravi", "Zoya"};
java.util.Arrays.sort(names);               // lexicographic
for (String n : names) System.out.println(n.toUpperCase());
String[] parts = "a,b,c".split(",");        // length 3
```

## String handling recap
| Method | Example | Result |
|---|---|---|
| `length()` | `"Java".length()` | 4 |
| `charAt(i)` | `"Java".charAt(2)` | 'v' |
| `indexOf(s)` | `"banana".indexOf("an")` | 1 |
| `substring(b,e)` | `"program".substring(3,6)` | "gra" |
| `compareTo` | `"apple".compareTo("banana")` | negative |
| `equalsIgnoreCase` | `"RPSC".equalsIgnoreCase("rpsc")` | true |
| `replace` | `"java".replace('a','o')` | "jovo" |
| `trim()` | `"  hi ".trim()` | "hi" |

## Vector (java.util)
- Growable array of objects; **synchronized** (thread-safe) — legacy class, part of the Collections framework since Java 1.2.
- Default capacity **10**; when full it **doubles** (ArrayList grows by 50%).

```java
import java.util.Vector;
Vector<Integer> v = new Vector<>();
v.addElement(5);   v.add(7);   v.add(0, 1);   // [1, 5, 7]
v.removeElement(5);                         // [1, 7]
System.out.println(v.size() + " " + v.capacity() + " " + v.elementAt(1));  // 2 10 7
```

| Vector | ArrayList |
|---|---|
| synchronized | not synchronized (faster) |
| grows 100% | grows 50% |
| legacy (Enumeration) | Iterator |

## Base classes & inheritance terms
- **Base class** = superclass = parent class; **derived class** = subclass = child class.
- `super.method()` calls the base-class version; `super(args)` calls the base-class constructor.
- `java.lang.Object` is the ultimate base class of every Java class.
""")

topic("gk", "g-ca", "Current affairs 2026 (Rajasthan)", r"""
> **Syllabus note:** the official RPSC syllabus lists general knowledge as **current affairs of India and Rajasthan**. Below are 2026 highlights gathered from monthly current-affairs consolidations (February, June and October 2026). Keep adding the latest months from a monthly source until the exam.

## Government & key people
| Post | Name |
|---|---|
| Chief Minister | Bhajan Lal Sharma |
| Deputy CM & Finance Minister (presented Budget 2026-27) | Diya Kumari |
| Leader of the Opposition | Tikaram Jully |
| Parliamentary Affairs Minister | Jogaram Patel |
| Assembly Speaker | Vasudev Devnani |

## Budget & economy (Feb 2026)
- **Budget 2026-27** total outlay about **₹6.11 lakh crore**; largest allocation to education, sports, art & culture.
- Announcements: 400 schools upgraded to **CM-RISE**; **Raj-PAHAL** (migrant children); **Raj-SURAKSHA** (emergency response); Lakhpati Didi loan limit raised from ₹1 lakh to ₹1.5 lakh; ₹32,000 crore for the **Yamuna water** project in Shekhawati; **Rajasthan State Testing Agency (RSTA)**; a Cyber Crime Control Centre.
- Economic Review 2025-26: GSDP (current prices) about **₹18.75 lakh crore**; per-capita income about **₹2.02 lakh**; renewable capacity over **31,500 MW**.
- **Alwar** — first district in India with 100% insurance coverage.
- Rajasthan is the top **wool** producer (~47% of India’s total).
- **Ram Jalsetu Link Project** — ~2.3 km aqueduct across the **Chambal** between Pipalda Samel (Kota) and Guhata (Bundi).
- **Khejri tree felling ban** across the state after the “Khejri Bachao Andolan” led by the Bishnoi community.

## Defence & security
| Event | Where |
|---|---|
| Exercise **Agni Varsha 2026** (integrated fire & manoeuvre) | Pokhran |
| **Vayu Astra-1** loitering munition trials (100 km strike) | Pokhran |
| **KAL** — India’s first indigenous long-range one-way attack drone | Pokhran |
| **Tarang Shakti 2026** (2nd edition, IAF multinational air exercise, 26 Sep–12 Oct) | Jodhpur |
| Exercise **Akhand Prahar-II** | Jaisalmer desert sector |
| Exercise **Jai se Vijay** — helicopter ops on NH-911 | near the border (Sapta Shakti Command) |
| **Strela-10** air-defence missile trial | Pokhran |

## Heritage, society & governance
- **Kumbhalgarh Fort** wall (~36 km, Rajsamand) ranked the **second-longest continuous wall** in the world after the Great Wall of China.
- **Jaipur** ranked 18th in Time Out’s World’s Best Cities for Art & Culture 2026 — the only Indian city in the top 20.
- **Jan Aadhaar** (family ID) integrated with **DigiLocker**.
- Rajasthan — first northern state (sixth in India) to complete **digital farmer IDs** (about 90 lakh cards).
- **Panchayat elections** in four phases, 23 Oct – 17 Nov 2026 (41 zila parishads, 14,403 gram panchayats).
- **Seva Setu campaign** (7–16 Oct 2026) — tax relief in urban local bodies.
- **Gahlod bridge over the Banas** — the state’s longest high-level bridge (3.34 km).
- First **multi-lane free-flow (MLFF)** tolling in the state at Daulatpura plaza on NH-48.
- **Great Indian Bustard** project won the Special Projects award at the Eco Warrior Awards 2026; birds released at Sam, Desert National Park.
- **Varishtha Nagrik Tirth Yatra Yojana 2026** — free pilgrimages for 56,000 senior citizens (50,000 by train, 6,000 by air).
- June 2026 Rajya Sabha polls: Satish Poonia & Alka Gurjar (BJP), Neeraj Dangi (Congress) elected unopposed.
- Quantum computing and AI labs announced at **MNIT Jaipur**.
""")

mcqs("r-analogy", [
 ("4 : 16 :: 6 : ?", "36 | 24 | 30 | 42", 0, "Square: 6² = 36."),
 ("ACE : BDF :: GIK : ?", "HJL | HIJ | IJL | HJK", 0, "Each letter +1."),
 ("Odd one out: 121, 144, 169, 196, 210", "144 | 169 | 210 | 196", 2, "Only 210 is not a perfect square."),
 ("Odd one out: Mouse, Keyboard, Scanner, Printer", "Mouse | Keyboard | Scanner | Printer", 3, "Printer is an output device; others are input devices."),
 ("Doctor : Hospital :: Teacher : ?", "Student | School | Book | Class", 1, "Workplace relationship."),
 ("If + means ×, − means ÷, × means +, ÷ means −, then 8 + 6 − 3 × 4 ÷ 2 = ?", "18 | 20 | 16 | 22", 0, "8×6÷3+4−2 = 16+4−2 = 18."),
 ("Statements: A ≥ B > C. Conclusion: A > C.", "True | False | Cannot be determined | Either", 0, "A ≥ B and B > C give A > C."),
 ("Statements: P ≥ Q ≤ R. Conclusion: P > R.", "True | False | Cannot be determined | Definitely equal", 2, "Opposite signs — no relation."),
 ("Odd one out: 3, 5, 7, 9, 11", "3 | 5 | 9 | 11", 2, "9 is not prime."),
 ("Cow : Herd :: Fish : ?", "Flock | Shoal | Pack | Pride", 1, "A group of fish is a shoal (or school)."),
 ("Odd one out: Java, Python, Oracle, C++", "Java | Python | Oracle | C++", 2, "Oracle is a DBMS/company; others are programming languages."),
 ("Bread : Flour :: Paper : ?", "Pulp | Ink | Book | Tree", 0, "Made from: paper is made from pulp."),
])

mcqs("n-bridge", [
 ("STP is defined in IEEE standard:", "802.1D | 802.1Q | 802.3 | 802.11", 0, "802.1D (RSTP is 802.1w)."),
 ("The root bridge in STP is the one with the:", "Highest MAC address | Lowest Bridge ID | Most ports | Highest priority number", 1, "Lowest priority+MAC wins."),
 ("Default STP bridge priority:", "4096 | 32768 | 65535 | 0", 1, "32768."),
 ("STP exchanges control messages called:", "LSAs | BPDUs | Hello packets | Traps", 1, "Bridge Protocol Data Units."),
 ("Main purpose of STP:", "Speed up routing | Prevent layer-2 loops | Assign IP addresses | Encrypt frames", 1, "Loops cause broadcast storms."),
 ("In which STP state does a port learn MAC addresses but not forward frames?", "Blocking | Listening | Learning | Forwarding", 2, "Learning state."),
 ("A learning bridge builds its table using:", "Destination MAC | Source MAC | IP address | Port number", 1, "Source MAC of incoming frames."),
 ("When a bridge receives a frame for an unknown destination it:", "Drops it | Floods it to all other ports | Sends it back | Asks a router", 1, "Flooding."),
 ("Rapid STP is defined in:", "802.1w | 802.1s | 802.1D | 802.1X", 0, "802.1w."),
 ("802.1Q VLAN ID field length:", "8 bits | 12 bits | 16 bits | 32 bits", 1, "12 bits → 4094 usable VLANs."),
 ("A switch port carrying traffic of multiple VLANs is a:", "Access port | Trunk port | Root port | Console port", 1, "Trunk with 802.1Q tags."),
 ("Communication between two VLANs requires a:", "Hub | Repeater | Router / layer-3 switch | Bridge", 2, "Inter-VLAN routing."),
 ("Each VLAN forms a separate:", "Collision domain only | Broadcast domain | Subnet mask | MAC address", 1, "Broadcasts stay inside the VLAN."),
 ("An algorithm that finds a minimum spanning tree:", "Dijkstra | Kruskal | Bellman-Ford | Floyd", 1, "Kruskal (and Prim)."),
])

mcqs("s-coding", [
 ("Structured programming uses only:", "Sequence, selection, repetition | Goto and labels | Recursion only | Sequence only", 0, "Böhm–Jacopini theorem."),
 ("“Go To Statement Considered Harmful” was written by:", "Dijkstra | Wirth | Knuth | Yourdon", 0, "Edsger Dijkstra, 1968."),
 ("Nassi–Shneiderman charts represent:", "Data structures | Structured procedural logic | Network topology | ER models", 1, "Box-based structured flowcharts."),
 ("The most formal code review technique is:", "Walkthrough | Inspection | Desk check | Pair programming", 1, "Fagan inspection with moderator and checklists."),
 ("User manual is part of:", "System documentation | User documentation | Operations documentation | Internal documentation", 1, "For end users."),
 ("A run book with backup schedules is:", "User documentation | Operations documentation | Program documentation | SRS", 1, "For computer operators."),
 ("Comments inside source code are:", "External documentation | Internal documentation | User documentation | Operations documentation", 1, "Internal."),
 ("CASE tools used for analysis and design diagrams are:", "Lower CASE | Upper CASE | I-CASE | Meta-CASE", 1, "Upper CASE."),
 ("Mapping a DFD where one input triggers one of many processing paths uses:", "Transform analysis | Transaction analysis | Normalisation | Levelling", 1, "Transaction analysis."),
 ("Program Design Language (PDL) is a form of:", "Machine code | Pseudocode | Assembly | UML", 1, "Structured English/pseudocode."),
])

mcqs("p-arrays", [
 ("Default initial capacity of a Vector:", "8 | 10 | 16 | 0", 1, "10."),
 ("When a Vector is full (default settings) it grows by:", "50% | 100% | 10 elements | 25%", 1, "Doubles."),
 ("Which is synchronized?", "ArrayList | Vector | LinkedList | HashSet", 1, "Vector methods are synchronized."),
 ("int[][] m = new int[3][4]; m.length is:", "3 | 4 | 12 | 7", 0, "Number of rows."),
 ("int[][] m = new int[3][4]; m[0].length is:", "3 | 4 | 12 | 0", 1, "Columns in row 0."),
 ("Arrays whose rows have different lengths are called:", "Sparse | Jagged | Dynamic | Linked", 1, "Jagged (ragged) arrays."),
 ("Accessing a[5] when a has length 5 causes:", "Compile error | ArrayIndexOutOfBoundsException | Returns 0 | NullPointerException", 1, "Runtime exception."),
 ("Default value of elements in a new String[3]:", "\"\" | null | \"null\" | 0", 1, "Object references default to null."),
 ("\"program\".substring(3, 6) returns:", "gra | ogr | gram | ram", 0, "Indices 3,4,5 → g, r, a."),
 ("\"banana\".indexOf(\"an\") returns:", "1 | 2 | 3 | 0", 0, "First occurrence at index 1."),
 ("\"a,b,c\".split(\",\").length is:", "2 | 3 | 5 | 1", 1, "Three parts."),
 ("Superclass is also called:", "Derived class | Base class | Child class | Inner class", 1, "Base/parent class."),
 ("Arrays in Java are:", "Primitive types | Objects | Structures | Pointers", 1, "Objects with a length field."),
 ("Method to add an element in Vector (legacy name):", "push() | addElement() | insert() | append()", 1, "addElement(); add() also works."),
 ("\"java\".replace('a','o') returns:", "jovo | java | jova | jvo", 0, "All occurrences replaced."),
])

mcqs("g-ca", [
 ("Who presented the Rajasthan Budget 2026-27?", "Bhajan Lal Sharma | Diya Kumari | Prem Chand Bairwa | Vasudev Devnani", 1, "Deputy CM and Finance Minister Diya Kumari.", "ca"),
 ("Total outlay of Rajasthan Budget 2026-27 was about:", "₹4.25 lakh crore | ₹5.37 lakh crore | ₹6.11 lakh crore | ₹7.5 lakh crore", 2, "About ₹6.11 lakh crore.", "ca"),
 ("Exercise Agni Varsha 2026 was held at:", "Suratgarh | Pokhran | Mahajan | Udaipur", 1, "Pokhran Field Firing Range, Jaisalmer.", "ca"),
 ("Tarang Shakti 2026 (2nd edition) was hosted at Air Force Station:", "Jaisalmer | Jodhpur | Bikaner | Uttarlai", 1, "Jodhpur, 26 Sep–12 Oct 2026.", "ca"),
 ("KAL, tested at Pokhran in 2026, is a:", "Tank | Long-range one-way attack drone | Radar | Air-defence gun", 1, "India’s first indigenous long-range one-way attack drone.", "ca"),
 ("In 2026, the wall of which fort was ranked the second-longest continuous wall in the world?", "Chittorgarh | Kumbhalgarh | Mehrangarh | Jaisalmer", 1, "Kumbhalgarh (~36 km), Rajsamand.", "ca"),
 ("First district in India to achieve 100% insurance coverage (2026):", "Jaipur | Alwar | Kota | Ajmer", 1, "Alwar.", "ca"),
 ("Ram Jalsetu Link Project aqueduct is being built across the:", "Banas | Chambal | Mahi | Luni", 1, "Chambal, between Kota and Bundi districts.", "ca"),
 ("Khejri Bachao Andolan (2026) was led largely by the:", "Bhil community | Bishnoi community | Meena community | Gujjar community", 1, "Bishnoi community; led to a statewide felling ban.", "ca"),
 ("Rajasthan’s Jan Aadhaar was integrated in 2026 with:", "UMANG | DigiLocker | CoWIN | e-Shram", 1, "DigiLocker.", "ca"),
 ("Rajasthan’s longest high-level bridge, opened in 2026 at Gahlod, is over the river:", "Chambal | Banas | Mahi | Kali Sindh", 1, "Banas; 3.34 km long.", "ca"),
 ("Rajasthan’s first multi-lane free-flow (MLFF) toll system (2026) is at:", "Shahjahanpur | Daulatpura (NH-48) | Kishangarh | Thikariya", 1, "Daulatpura toll plaza, Delhi–Jaipur NH-48.", "ca"),
 ("Leader of the Opposition in the Rajasthan Assembly (2026):", "Ashok Gehlot | Tikaram Jully | Sachin Pilot | Govind Singh Dotasra", 1, "Tikaram Jully.", "ca"),
 ("Rajasthan accounts for roughly what share of India’s wool production?", "15% | 30% | 47% | 70%", 2, "About 47% (FY 2023-24).", "ca"),
 ("Vayu Astra-1 loitering munition trials (2026) hit a target at a distance of about:", "10 km | 50 km | 100 km | 500 km", 2, "100 km, at Pokhran.", "ca"),
 ("In Time Out’s 2026 list of World’s Best Cities for Art & Culture, Jaipur ranked:", "5th | 18th | 25th | 1st", 1, "18th; the only Indian city in the top 20.", "ca"),
 ("Rajasthan panchayat elections in 2026 were held in how many phases?", "2 | 3 | 4 | 5", 2, "Four phases, 23 Oct – 17 Nov 2026.", "ca"),
 ("Under the Varishtha Nagrik Tirth Yatra Yojana 2026, how many senior citizens travel by air?", "2,000 | 6,000 | 10,000 | 50,000", 1, "6,000 by air and 50,000 by train.", "ca"),
 ("Who were elected unopposed to the Rajya Sabha from Rajasthan in June 2026 on BJP tickets?", "Satish Poonia and Alka Gurjar | Madan Rathore and Rajendra Gehlot | Ghanshyam Tiwari and Satish Poonia | Alka Gurjar and Diya Kumari", 0, "Neeraj Dangi was elected for Congress.", "ca"),
 ("Rajasthan became the first northern state to complete digital identification of:", "Students | Farmers | Labourers | Pensioners", 1, "About 90 lakh farmer ID cards.", "ca"),
])

ff("Networks", """
STP = Spanning Tree Protocol
RSTP = Rapid Spanning Tree Protocol
BPDU = Bridge Protocol Data Unit
MLFF = Multi-Lane Free Flow
""")
ff("SAD / SE", """
N-S chart = Nassi–Shneiderman chart
PDL = Program Design Language
I-CASE = Integrated Computer-Aided Software Engineering
""")
ff("GK", """
RSTA = Rajasthan State Testing Agency
GSDP = Gross State Domestic Product
""")
