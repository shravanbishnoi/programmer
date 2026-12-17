from lib import syl
P1,P2=1,2
R="Reasoning, numerical analysis & GK"; D="Database management systems"; N="Data communication & computer networks"
S="System analysis & design"; J="Programming concepts"
for i,t in [("Problem solving",["r-quant","r-arrange","r-analogy"]),("Data interpretation",["r-ds"]),("Data sufficiency",["r-ds"]),
 ("Logical & analytical reasoning",["r-series","r-coding","r-blood","r-direction","r-syllogism","r-arrange","r-analogy"]),
 ("General knowledge & current affairs — India & Rajasthan",["g-ca","g-raj-hist","g-raj-geo","g-raj-culture","g-india"])]: syl(P1,R,i,t)
for i,t in [("ER diagrams & data models (relational, object-oriented)",["d-basics","d-er","d-relational","d-adv"]),
 ("Database design & normalization",["d-norm"]),("Relational algebra",["d-relational"]),
 ("SQL & application development: embedded SQL, stored procedures, triggers, views, constraints",["d-sql"]),
 ("RDBMS internals: file organization, B / B+ trees",["d-storage"]),("Query processing & optimization, join algorithms",["d-query"]),
 ("Transactions: concurrency control, recovery, serializability, two-phase locking",["d-txn"])]: syl(P1,D,i,t)
for i,t in [("Network architecture & models",["n-basics"]),("Switching (circuit, packet, message)",["n-physical"]),
 ("Physical layer",["n-physical"]),("Data link layer, framing, error control",["n-datalink"]),("Retransmission (ARQ: stop-and-wait, GBN, SR)",["n-datalink"]),
 ("Multiple access: ALOHA, CSMA/CD, Ethernet",["n-mac"]),("LAN topologies & devices",["n-basics","n-mac"]),
 ("Routing & spanning trees",["n-network","n-bridge"]),("TCP/IP, IP networking, transport layer",["n-network","n-transport"]),
 ("DNS & application protocols",["n-app"]),("Firewalls, intrusion detection & prevention",["n-security"]),("Network management",["n-mgmt"])]: syl(P1,N,i,t)
for i,t in [("System concepts",["s-concepts"]),("System development life cycle",["s-sdlc"]),("Feasibility study & cost-benefit analysis",["s-feasibility"]),
 ("Prototyping",["s-sdlc"]),("Analysis tools: DFD, data dictionary, decision trees & tables",["s-tools"]),
 ("Form design, input & output design",["s-design"]),("Object-oriented design",["s-ood"]),("Software life cycle & engineering paradigms",["s-sdlc","s-se"]),
 ("Modular & procedural design",["s-design","s-coding"]),("Coding & documentation",["s-coding"]),("Testing & verification",["s-testing"]),("Maintenance",["s-testing"])]: syl(P2,S,i,t)
for i,t in [("Internet fundamentals",["p-internet"]),("Java: bytecode & its advantages",["p-java"]),
 ("OOP: encapsulation, inheritance, polymorphism, coupling & cohesion",["p-oop"]),("Exceptions",["p-exceptions"]),
 ("Variables, control flow, input/output",["p-java","p-io"]),("Arrays, multidimensional arrays, arrays of strings, Vector, base classes",["p-arrays","p-oop"]),
 ("Strings",["p-java","p-arrays"]),("File I/O",["p-io"]),("Constructors",["p-oop"]),("JSP",["p-jsp"]),("RMI",["p-rmi"]),
 ("Applets",["p-applet"]),("Servlets",["p-servlet"]),(".NET framework & visual programming interface",["p-dotnet"])]: syl(P2,J,i,t)
