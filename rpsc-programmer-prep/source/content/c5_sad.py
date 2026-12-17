from lib import *

subject("sad", "System Analysis & Design / Software Engineering", 2,
        "System concepts, SDLC, feasibility, DFDs, data dictionary, decision tables, design, testing, maintenance.")

topic("sad", "s-concepts", "System concepts & the system analyst", r"""
## What is a system?
A set of interrelated components working together towards a **common objective**.

**Elements**: input, process, output, feedback, control, environment, boundary, interface.

**Characteristics**: organisation, interaction, interdependence, integration, central objective.

| Type | Example |
|---|---|
| Physical vs abstract | computer vs model/equation |
| Open vs closed | business (interacts with environment) vs sealed chemical reaction |
| Deterministic vs probabilistic | program vs weather |
| Man-made info systems | TPS, MIS, DSS, ESS, expert systems |

## Information system pyramid
```mermaid
flowchart TB
  E["ESS / EIS — top management, strategic"] --> D["DSS — semi-structured decisions"]
  D --> M["MIS — middle management, summary reports"]
  M --> T["TPS — operations, day-to-day transactions"]
```

## Role of the system analyst
Change agent, investigator & monitor, architect, psychologist, motivator, intermediary between users and programmers. Skills: interpersonal + analytical + technical + management.

## Fact-finding techniques
Interviews (structured / unstructured), **questionnaires** (open / closed), on-site observation, record review, **JAD** sessions, prototyping, research.
""")

topic("sad", "s-sdlc", "SDLC & process models", r"""
## SDLC phases
```steps
1. Preliminary investigation / problem identification
2. Feasibility study
3. System analysis (requirements: SRS)
4. System design (logical → physical)
5. Coding / development
6. Testing
7. Implementation (conversion, training)
8. Maintenance & evaluation
```

## Process models
| Model | Key idea | Best when |
|---|---|---|
| **Waterfall** (Royce, 1970) | linear, phase by phase | requirements stable |
| V-model | testing phase for each dev phase | safety-critical |
| **Prototyping** | throwaway or evolutionary mock-up | unclear requirements |
| Incremental | deliver in builds | early partial delivery |
| **Spiral** (Boehm, 1986) | iterations with **risk analysis** | large, high-risk |
| RAD | 60–90 day cycles, reusable components | modular, skilled team |
| Agile (Scrum, XP) | sprints, working software, change welcome | changing needs |

```mermaid
flowchart TB
  R["Requirements"] --> D["Design"] --> I["Implementation"] --> T["Testing"] --> De["Deployment"] --> M["Maintenance"]
```
Spiral quadrants: **determine objectives → risk analysis → engineering → planning (customer evaluation)**.

## Agile vocabulary
Scrum: product owner, scrum master, team; product backlog, sprint (2–4 weeks), daily stand-up, sprint review, retrospective. XP: pair programming, TDD, continuous integration, refactoring.
""")

topic("sad", "s-feasibility", "Feasibility study & cost-benefit analysis", r"""
## Types of feasibility — remember **TELOS**
| Type | Question |
|---|---|
| **T**echnical | do we have the technology & skills? |
| **E**conomic | do benefits exceed costs? (most important for management) |
| **L**egal | any legal conflicts? |
| **O**perational | will users accept and use it? (behavioural) |
| **S**chedule | can it be done in time? |

## Cost-benefit analysis
- Costs: hardware, software, personnel, facility, operating, supply.
- Benefits: tangible (cost savings) and intangible (better decisions, goodwill).

| Method | Formula / idea |
|---|---|
| **Payback period** | years to recover the initial investment |
| **Net present value** | Σ benefits/(1+i)ᵗ − cost; accept if NPV > 0 |
| Present value | F / (1 + i)ⁿ |
| **ROI** | (net benefit / cost) × 100 |
| Break-even | point where total cost = total benefit |

```steps
Investment ₹ 5,00,000; yearly saving ₹ 1,25,000. Payback period?
Payback = investment / annual inflow
= 5,00,000 / 1,25,000
= 4 years
```

## Outputs of feasibility study
Feasibility report → go / no-go decision by management (steering committee).
""")

topic("sad", "s-tools", "DFD, data dictionary, decision tables & trees", r"""
## Data Flow Diagram (DFD)
| Element | Yourdon/DeMarco | Gane & Sarson |
|---|---|---|
| Process | circle (bubble) | rounded rectangle |
| Data flow | arrow | arrow |
| Data store | two parallel lines | open-ended rectangle |
| External entity | rectangle | square (shaded) |

```mermaid
flowchart LR
  S["Student (external entity)"] -->|application form| P1(("1.0 Validate application"))
  P1 -->|valid record| D1[("D1 Applicants")]
  P1 -->|admit card| S
  D1 --> P2(("2.0 Generate result"))
  P2 -->|result| S
```
- **Level 0 = context diagram**: one process for the whole system + external entities.
- Levels 1, 2… explode processes. **Balancing**: inputs/outputs of a child diagram must match its parent.
- Rules: data can’t flow directly between two stores or two external entities without a process; every process has ≥ 1 input and ≥ 1 output (no **black holes** or **miracles**).
- DFDs show **data flow**, not control/timing (that is a flowchart).

## Data dictionary
Repository of data about data — names, aliases, types, flows, stores, processes. Notation:

| Symbol | Meaning |
|---|---|
| = | is composed of |
| + | and |
| [ a ¦ b ] | either/or |
| { } | iteration |
| ( ) | optional |
| * * | comment |
| @ | key field |

`order = @order_no + customer_name + {item + qty} + (discount)`

## Process logic tools
- **Structured English**: IF-THEN-ELSE, DO WHILE, in plain English.
- **Decision table**: conditions & actions in four quadrants — condition stub, condition entry, action stub, action entry. Rules = 2ⁿ for n binary conditions.
- **Decision tree**: graphical branching, easy to read for few conditions.
- **Pseudocode**, **flowcharts**.

| Decision table | C1: Customer > 5 years | Y | Y | N | N |
|---|---|---|---|---|---|
| | C2: Order > ₹ 10,000 | Y | N | Y | N |
| Actions | 10% discount | X | | | |
| | 5% discount | | X | X | |
| | No discount | | | | X |

## Other tools
- **IPO / HIPO chart**: Input–Process–Output; HIPO = Hierarchy + IPO (IBM). Visual table of contents.
- **Structure chart**: modules, data couples (open circle arrow), control flags (filled circle arrow).
- **Gantt chart** (schedule bars), **PERT/CPM** (critical path = longest path).
- **System flowchart** shows physical media & programs.
""")

topic("sad", "s-design", "System design: input, output, form & file design", r"""
## Logical vs physical design
Logical = what (DFDs, data models). Physical = how (hardware, files, programs, screens).

## Input design
Goals: accuracy, ease, consistency, simplicity, attractiveness. **Validation checks**: range, limit, format/picture, completeness, consistency, existence, **check digit** (e.g. modulus-11), batch totals / **hash totals**.

## Output design
External (to customers: invoices), internal (reports: detailed, summary, exception), turnaround documents (go out, come back as input — e.g. utility bill stub).

## Form design
- Classes: action forms, memory forms, report forms.
- Layout: zoning, captions (line, box, below-line), ballot-box & check-off styles, flow left-to-right / top-to-bottom.
- Types: flat forms, unit-set/snap-out forms, continuous strip forms, NCR (carbonless) paper.

## Screen / UI design
Menu, form-fill, command line, GUI, dialogue boxes; consistency, feedback, error prevention, undo.

## Modular & structured design
- **Top-down** decomposition, **stepwise refinement** (Wirth).
- Good module: **high cohesion, low coupling**.
- **Fan-in** high (reuse) and **fan-out** moderate (≤ 7) are good.
- Factoring, span of control, scope of effect within scope of control.

## Coupling (worst → best)
Content → Common → External → Control → Stamp → **Data** (best)

## Cohesion (worst → best)
Coincidental → Logical → Temporal → Procedural → Communicational → Sequential → **Functional** (best)
""")

topic("sad", "s-ood", "Object-oriented analysis & design, UML", r"""
## OO concepts in design
Object, class, encapsulation, inheritance, polymorphism, abstraction, message passing.

## UML (Unified Modeling Language) — Booch, Rumbaugh, Jacobson (“three amigos”), OMG standard
| Structural diagrams | Behavioural diagrams |
|---|---|
| Class | **Use case** |
| Object | Sequence |
| Component | Communication (collaboration) |
| Deployment | State machine |
| Package | Activity |
| Composite structure | Timing, interaction overview |

## Relationships in class diagrams
| Relationship | Notation | Example |
|---|---|---|
| Association | plain line | Teacher — Student |
| Aggregation (weak has-a) | hollow diamond | Department ◇— Professor |
| Composition (strong has-a) | filled diamond | House ◆— Room |
| Generalisation (is-a) | hollow triangle arrow | Car ▷ Vehicle |
| Dependency | dashed arrow | uses |
| Realisation | dashed line + hollow triangle | class implements interface |

## Use case relationships
`<<include>>` (always performed — base → included), `<<extend>>` (optional, extension → base), generalisation between actors.

```mermaid
sequenceDiagram
  actor U as Candidate
  participant W as Web form
  participant S as Server
  participant D as Database
  U->>W: fill application
  W->>S: submit()
  S->>D: insert record
  D-->>S: OK
  S-->>W: application ID
  W-->>U: show confirmation
```
""")

topic("sad", "s-se", "Software engineering: requirements, estimation & quality", r"""
## Requirements
- **Functional** (what the system does) vs **non-functional** (performance, security, usability).
- **SRS** — IEEE 830; qualities: correct, unambiguous, complete, consistent, verifiable, modifiable, traceable.
- Elicitation → analysis → specification → validation.

## Estimation
| Technique | Note |
|---|---|
| LOC / KLOC | size measure |
| **Function points** (Albrecht) | EI, EO, EQ, ILF, EIF; FP = UFP × VAF, VAF = 0.65 + 0.01 × ΣFi |
| **COCOMO** (Boehm 1981) | Effort = a(KLOC)ᵇ person-months |
| Putnam / SLIM | Rayleigh curve |

COCOMO modes: **Organic** (a = 2.4, b = 1.05), **Semi-detached** (3.0, 1.12), **Embedded** (3.6, 1.20). Time = c(Effort)ᵈ.

## Metrics
- **Cyclomatic complexity** V(G) = E − N + 2P = number of decision points + 1 = number of regions.
- Halstead metrics (operators/operands).

## Quality & process
- **CMM / CMMI levels**: 1 Initial → 2 Repeatable (Managed) → 3 Defined → 4 Managed (Quantitatively) → 5 Optimizing.
- ISO 9001, Six Sigma (3.4 defects per million).
- **SCM** (software configuration management): baselines, version control, change control.
- **Risk management**: identify → analyse → plan → monitor; RMMM.
""")

topic("sad", "s-testing", "Testing, verification & maintenance", r"""
## Verification vs validation
- **Verification**: “Are we building the product right?” — reviews, walkthroughs, inspections (static).
- **Validation**: “Are we building the right product?” — testing against user needs (dynamic).

## Levels
```mermaid
flowchart LR
  U["Unit"] --> I["Integration"] --> S["System"] --> A["Acceptance (alpha / beta)"]
```
- Integration: **top-down** (uses **stubs**), **bottom-up** (uses **drivers**), big-bang, sandwich.
- **Alpha** test at developer’s site with users; **beta** at user’s site.
- **Regression** testing — re-test after changes. **Smoke** test — basic build check.

## Techniques
| Black box (functional) | White box (structural) |
|---|---|
| Equivalence partitioning | Statement coverage |
| **Boundary value analysis** | Branch / decision coverage |
| Cause-effect graphing | **Basis path testing** (cyclomatic complexity) |
| Decision table testing | Condition, loop, data-flow testing |

Grey box = partial knowledge of internals. Mutation testing evaluates test-suite quality.

## Debugging approaches
Brute force, backtracking, cause elimination.

## Maintenance types
| Type | Share (approx.) | Purpose |
|---|---|---|
| Corrective | ~20% | fix bugs |
| **Adaptive** | ~25% | adapt to new environment (OS, law) |
| **Perfective** | ~50% | enhancements, new features |
| Preventive | ~5% | improve future maintainability (re-engineering) |

## Implementation / conversion methods
Direct (cut-over), **parallel** (safest, costly), pilot, phased.

Reverse engineering, re-engineering, legacy systems; Lehman’s laws of software evolution.
""")

mcqs("s-concepts", [
 ("A system that interacts with its environment is called:", "Closed system | Open system | Deterministic system | Abstract system", 1, "Open systems exchange input/output with the environment."),
 ("The information system used by top management for strategic decisions:", "TPS | MIS | ESS/EIS | OAS", 2, "Executive support systems."),
 ("DSS mainly supports:", "Structured decisions | Semi-structured & unstructured decisions | Payroll | Data entry", 1, "Decision support systems."),
 ("Which is NOT an element of a system?", "Input | Feedback | Boundary | Compiler", 3, "Compiler is a tool, not a generic system element."),
 ("Joint Application Development (JAD) is a:", "Testing technique | Fact-finding / requirements technique | Coding standard | Costing method", 1, "Workshops with users and developers."),
 ("A questionnaire with fixed choices is:", "Open-ended | Closed | Unstructured | Free form", 1, "Closed questionnaire."),
 ("The system analyst acts mainly as a:", "Programmer | Change agent & intermediary | Database only | Tester only", 1, "Bridges users and technical staff."),
 ("Day-to-day routine transactions are handled by:", "TPS | DSS | ESS | Expert system", 0, "Transaction processing system."),
 ("Feedback in a system is used for:", "Input | Control | Storage | Output only", 1, "Compares output with goals."),
])

mcqs("s-sdlc", [
 ("Which model includes explicit risk analysis in each loop?", "Waterfall | Spiral | RAD | V-model", 1, "Boehm’s spiral model."),
 ("Waterfall model is best when:", "Requirements are unclear | Requirements are well understood and stable | Risk is high | Rapid delivery needed", 1, "Linear sequence."),
 ("Prototyping is most useful when:", "Requirements are clear | Requirements are unclear | Project is tiny | Maintenance phase", 1, "Helps users discover needs."),
 ("RAD typically delivers a system in:", "60–90 days | 1–2 years | 6 months | 1 week", 0, "Short time box with reusable components."),
 ("In V-model, unit testing corresponds to:", "Requirements | Architectural design | Detailed (module) design | Acceptance", 2, "Each dev phase has a matching test level."),
 ("Scrum time-boxed iteration is called:", "Release | Sprint | Epic | Spike", 1, "Sprint (2–4 weeks)."),
 ("Pair programming is a practice of:", "Waterfall | Extreme Programming | Spiral | RAD", 1, "XP."),
 ("The first phase of SDLC is:", "Design | Preliminary investigation | Coding | Testing", 1, "Problem identification."),
 ("Spiral model was proposed by:", "Royce | Boehm | Albrecht | Yourdon", 1, "Barry Boehm, 1986."),
 ("Which model delivers the system in builds of increasing functionality?", "Incremental | Waterfall | Big-bang | Code-and-fix", 0, "Incremental model."),
])

mcqs("s-feasibility", [
 ("Feasibility study about user acceptance is:", "Technical | Economic | Operational | Legal", 2, "Operational (behavioural) feasibility."),
 ("Cost-benefit analysis is part of:", "Technical feasibility | Economic feasibility | Schedule feasibility | Legal feasibility", 1, "Economic feasibility."),
 ("Investment ₹ 5 lakh, yearly saving ₹ 1.25 lakh. Payback period:", "3 years | 4 years | 5 years | 2.5 years", 1, "5 / 1.25 = 4."),
 ("A project is accepted under NPV if:", "NPV < 0 | NPV > 0 | NPV = cost | NPV is negative and small", 1, "Positive NPV adds value."),
 ("Better decision-making from a new system is an example of:", "Tangible benefit | Intangible benefit | Fixed cost | Operating cost", 1, "Hard to measure in money."),
 ("Break-even point is where:", "Costs exceed benefits | Total cost equals total benefit | Benefits are zero | Payback is negative", 1, "No profit, no loss."),
 ("Present value of ₹ 1,210 receivable after 2 years at 10%:", "₹ 1,000 | ₹ 1,100 | ₹ 1,089 | ₹ 1,210", 0, "1210 / 1.21 = 1000."),
])

mcqs("s-tools", [
 ("Context diagram is the DFD of level:", "0 | 1 | 2 | 3", 0, "Level 0 — whole system as one process."),
 ("In Yourdon/DeMarco notation a process is drawn as a:", "Rectangle | Circle | Open rectangle | Diamond", 1, "Bubble."),
 ("Matching inputs/outputs between parent and child DFDs is called:", "Levelling | Balancing | Partitioning | Normalising", 1, "Balancing."),
 ("A process with inputs but no outputs in a DFD is a:", "Miracle | Black hole | Grey hole | Sink", 1, "Black hole."),
 ("Data dictionary symbol ‘{ }’ denotes:", "Optional | Iteration | Selection | Comment", 1, "Repetition."),
 ("Data dictionary symbol ‘( )’ denotes:", "Optional | Iteration | Either/or | Key", 0, "Optional element."),
 ("Number of rules in a complete decision table with 4 binary conditions:", "8 | 16 | 4 | 32", 1, "2⁴ = 16."),
 ("HIPO was developed by:", "IBM | Microsoft | Oracle | Sun", 0, "IBM."),
 ("DFDs do NOT show:", "Data stores | Data flows | Control logic and timing | External entities", 2, "No control flow."),
 ("Critical path in PERT/CPM is the:", "Shortest path | Longest path | Cheapest path | Path with most nodes", 1, "Determines minimum project duration."),
 ("Decision tables have how many quadrants?", "2 | 3 | 4 | 5", 2, "Condition stub/entry, action stub/entry."),
 ("In a structure chart, a filled-circle arrow shows a:", "Data couple | Control flag | Module call | Loop", 1, "Control flag."),
 ("Data flow directly between two data stores is:", "Allowed | Not allowed — must pass through a process | Allowed in level 0 | Required", 1, "A process must move data."),
])

mcqs("s-design", [
 ("Best type of coupling:", "Content | Common | Control | Data", 3, "Data coupling is loosest."),
 ("Worst type of cohesion:", "Functional | Coincidental | Sequential | Temporal", 1, "Coincidental."),
 ("Best type of cohesion:", "Logical | Functional | Procedural | Communicational", 1, "Functional cohesion."),
 ("A good design has:", "High coupling, low cohesion | Low coupling, high cohesion | High coupling and cohesion | Low both", 1, "Independent, focused modules."),
 ("Elements grouped because they execute at the same time (e.g. initialisation) show:", "Temporal cohesion | Logical cohesion | Functional cohesion | Sequential", 0, "Temporal."),
 ("Modules sharing global data show:", "Data coupling | Common coupling | Stamp coupling | Control coupling", 1, "Common coupling."),
 ("Passing a whole record when only one field is needed is:", "Data coupling | Stamp coupling | Content coupling | Control coupling", 1, "Stamp coupling."),
 ("A document sent out and later returned as input is a:", "Exception report | Turnaround document | Summary report | Action form", 1, "E.g. bill payment stub."),
 ("Check digit validation detects:", "Range errors | Transcription & transposition errors | Duplicate records | Missing fields", 1, "Modulus-11 etc."),
 ("Stepwise refinement was proposed by:", "Wirth | Dijkstra | Parnas | Codd", 0, "Niklaus Wirth."),
 ("An exception report shows:", "All transactions | Only items outside normal limits | Summaries | Archived data", 1, "Management by exception."),
 ("Hash total is a validation check that:", "Has meaning | Sums a non-financial field to verify batches | Encrypts data | Sorts data", 1, "Meaningless sum used for control."),
])

mcqs("s-ood", [
 ("UML was developed by:", "Booch, Rumbaugh and Jacobson | Codd and Date | Boehm and Royce | Yourdon and DeMarco", 0, "The three amigos; standardised by OMG."),
 ("Which is a behavioural UML diagram?", "Class | Component | Sequence | Deployment", 2, "Sequence diagrams show interaction over time."),
 ("Filled diamond in a class diagram represents:", "Aggregation | Composition | Inheritance | Dependency", 1, "Composition (strong ownership)."),
 ("Hollow triangle arrowhead represents:", "Association | Generalisation | Composition | Dependency", 1, "Inheritance (is-a)."),
 ("Use-case relationship for mandatory common behaviour:", "<<extend>> | <<include>> | Generalisation | Association", 1, "Include."),
 ("Diagram showing physical nodes and artefacts:", "Deployment | Component | Activity | State", 0, "Deployment diagram."),
 ("Which UML diagram is closest to a flowchart?", "Activity | Class | Object | Package", 0, "Activity diagram."),
 ("A dashed line with hollow triangle means:", "Realisation | Aggregation | Association | Generalisation", 0, "Class realises an interface."),
])

mcqs("s-se", [
 ("COCOMO was proposed by:", "Albrecht | Boehm | Putnam | Halstead", 1, "Barry Boehm, 1981."),
 ("Basic COCOMO organic mode effort:", "2.4(KLOC)^1.05 | 3.0(KLOC)^1.12 | 3.6(KLOC)^1.20 | 2.0(KLOC)^1.0", 0, "Organic coefficients."),
 ("Function point analysis was introduced by:", "Boehm | Albrecht | McCabe | Royce", 1, "Allan Albrecht (IBM)."),
 ("Cyclomatic complexity of a graph with 9 edges, 7 nodes, 1 component:", "3 | 4 | 2 | 5", 1, "9 − 7 + 2 = 4."),
 ("Cyclomatic complexity was proposed by:", "McCabe | Halstead | Putnam | Boehm", 0, "Thomas McCabe, 1976."),
 ("CMM level 3 is:", "Initial | Repeatable | Defined | Optimizing", 2, "Defined."),
 ("Highest CMM level:", "Managed | Optimizing | Defined | Repeatable", 1, "Level 5 Optimizing."),
 ("IEEE standard for SRS:", "IEEE 829 | IEEE 830 | IEEE 1012 | IEEE 802", 1, "830 (829 is test documentation)."),
 ("Response time is a:", "Functional requirement | Non-functional requirement | Design constraint only | Use case", 1, "Performance requirement."),
 ("VAF in function points ranges from:", "0 to 1 | 0.65 to 1.35 | 1 to 2 | 0.5 to 1.5", 1, "0.65 + 0.01×(0…70)."),
 ("Six Sigma target is:", "3.4 defects per million opportunities | 1 defect per thousand | Zero defects | 6 defects per million", 0, "3.4 DPMO."),
 ("A program with 3 independent IF statements (no loops) has cyclomatic complexity:", "3 | 4 | 6 | 8", 1, "Decisions + 1 = 4."),
])

mcqs("s-testing", [
 ("“Are we building the product right?” is:", "Validation | Verification | Debugging | Certification", 1, "Verification."),
 ("Top-down integration testing requires:", "Drivers | Stubs | Both | Neither", 1, "Stubs replace lower modules."),
 ("Bottom-up integration testing requires:", "Stubs | Drivers | Mocks only | Nothing", 1, "Drivers call lower modules."),
 ("Boundary value analysis is a:", "White box technique | Black box technique | Debugging method | Static review", 1, "Black box."),
 ("Basis path testing is based on:", "Equivalence classes | Cyclomatic complexity | Boundary values | User stories", 1, "Independent paths = V(G)."),
 ("Testing by users at the developer’s site:", "Beta | Alpha | Regression | Unit", 1, "Alpha."),
 ("Re-testing after modification to catch new bugs is:", "Smoke | Regression | Stress | Acceptance", 1, "Regression testing."),
 ("Maintenance for new OS/hardware/law changes:", "Corrective | Adaptive | Perfective | Preventive", 1, "Adaptive."),
 ("Largest share of maintenance effort is usually:", "Corrective | Adaptive | Perfective | Preventive", 2, "Enhancements (~50%)."),
 ("Safest system conversion method:", "Direct | Parallel | Pilot | Phased", 1, "Old and new run together."),
 ("Range 1–100 valid. Boundary values to test:", "1, 100 only | 0, 1, 100, 101 | 50 | 10, 90", 1, "Just inside and just outside."),
 ("Walkthroughs and inspections are examples of:", "Dynamic testing | Static testing | Load testing | Beta testing", 1, "No code execution."),
 ("Testing the system under extreme load beyond limits:", "Stress testing | Unit testing | Smoke testing | Alpha testing", 0, "Stress testing."),
 ("Mutation testing evaluates:", "Code speed | Quality of test cases | UI | Database", 1, "Kills mutants to check test strength."),
])

ff("SAD / SE", """
SDLC = System (Software) Development Life Cycle
SRS = Software Requirements Specification
DFD = Data Flow Diagram
ERD = Entity Relationship Diagram
HIPO = Hierarchy plus Input-Process-Output
IPO = Input Process Output
JAD = Joint Application Development
RAD = Rapid Application Development
CASE = Computer-Aided Software Engineering
UML = Unified Modeling Language
OMG = Object Management Group
OOAD = Object-Oriented Analysis and Design
TPS = Transaction Processing System
MIS = Management Information System
DSS = Decision Support System
ESS = Executive Support System
EIS = Executive Information System
PERT = Program Evaluation and Review Technique
CPM = Critical Path Method
COCOMO = Constructive Cost Model
FP = Function Point
KLOC = Kilo Lines of Code
VAF = Value Adjustment Factor
CMM = Capability Maturity Model
CMMI = Capability Maturity Model Integration
SCM = Software Configuration Management
RMMM = Risk Mitigation, Monitoring and Management
NPV = Net Present Value
ROI = Return on Investment
BVA = Boundary Value Analysis
TDD = Test-Driven Development
XP = Extreme Programming
SQA = Software Quality Assurance
ISO = International Organization for Standardization
IEEE = Institute of Electrical and Electronics Engineers
""")
