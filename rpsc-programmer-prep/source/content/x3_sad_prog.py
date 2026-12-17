from lib import X

X("s-concepts", """
System | Interrelated components working together towards a common goal.
Subsystem | A system that is part of a larger system.
Open system | Interacts with its environment through inputs and outputs.
Closed system | Has no interaction with its environment (rare in practice).
Feedback | Output information returned to control or improve the system.
Information system | People, procedures, data and technology that collect, process and distribute information.
System analyst | Person who studies business problems and designs information-system solutions.
""", r"""
**Example — college admission system.**
Input: application forms · Process: verify, merit list · Output: admission letters · Feedback: seat-vacancy report adjusts next round · Environment: university rules, students · Boundary: what the admission office controls.

**Example — which information system?**
Billing at a counter → **TPS**; monthly sales by region for managers → **MIS**; “what-if” price analysis → **DSS**; 5-year strategy dashboard → **ESS**.
""", """
Definitions & elements | Which is NOT an element of a system? | Input, process, output, feedback, control, environment, boundary, interface.
Types of systems | A business is an open or closed system? | Open.
Levels of information systems | Which system supports semi-structured decisions? | DSS.
Analyst’s role | The analyst acts mainly as? | Change agent / intermediary.
Fact-finding | Best technique for many users spread out? | Questionnaire.
""")

X("s-sdlc", """
SDLC | Structured sequence of phases to plan, build, deploy and maintain an information system.
Waterfall model | Linear sequential model where each phase completes before the next.
Prototype | Early working model built to clarify requirements.
Spiral model | Iterative model with risk analysis in every loop (Boehm).
Incremental model | System delivered in builds that add functionality.
RAD | Rapid Application Development using reusable components and short time boxes.
Agile | Iterative approach valuing working software, collaboration and responding to change.
""", r"""
**Example — choosing a model.**
- Government payroll with fixed rules → **Waterfall**.
- New citizen-portal where officials can’t describe the screens → **Prototyping**.
- Defence software with high technical risk → **Spiral**.
- Start-up app needing weekly changes → **Agile (Scrum)**.

**Example — Scrum in one sprint.** Product backlog (all features) → sprint planning picks 10 items → 2-week sprint with daily stand-ups → sprint review (demo) → retrospective (improve the process).
""", """
Model features | Which model includes risk analysis? | Spiral.
Model selection | Requirements unclear — which model? | Prototyping.
Phase order | First phase of SDLC? | Preliminary investigation.
V-model mapping | Unit testing corresponds to? | Detailed design.
Agile terms | Time-boxed iteration in Scrum? | Sprint.
""")

X("s-feasibility", """
Feasibility study | Assessment of whether a proposed system is worth building.
Technical feasibility | Availability of technology and skills.
Economic feasibility | Whether benefits outweigh costs (cost-benefit analysis).
Operational feasibility | Whether users will accept and use the system.
Payback period | Time needed for savings to recover the investment.
Net present value (NPV) | Sum of discounted benefits minus cost.
Tangible / intangible benefit | Measurable in money / hard to measure (goodwill, better decisions).
""", r"""
**Example — payback with uneven savings.** Cost ₹ 10 lakh; savings: Y1 ₹ 3 L, Y2 ₹ 4 L, Y3 ₹ 5 L.
After Y2: 7 L recovered; need 3 L more of Y3’s 5 L → 0.6 year → payback = **2.6 years**.

**Example — NPV at 10%.** Cost ₹ 1,000; benefit ₹ 1,210 after 2 years → PV = 1210/1.21 = 1000 → NPV = **0** (break-even).

**Example — classify costs.** Server purchase → one-time; electricity, salaries → recurring; staff training → one-time (development).
""", """
Feasibility type | User resistance falls under? | Operational.
Payback / PV / NPV | Payback for ₹ 6 L cost and ₹ 1.5 L savings per year? | Investment ÷ annual saving.
Benefit classification | Better decision-making is a? | Intangible benefit.
Cost classification | Salary of operators is? | Recurring cost.
Decision rule | Accept a project when NPV is? | Greater than 0.
""")

X("s-tools", """
DFD | Data flow diagram — shows how data moves through processes, stores and external entities.
Context diagram | Level-0 DFD showing the whole system as one process.
Data store | Place where data rests (file, table).
External entity | Source or destination of data outside the system.
Balancing | Inputs/outputs of a child DFD must match its parent process.
Data dictionary | Central repository describing every data element, flow and store.
Decision table | Tabular form of conditions, condition combinations (rules) and actions.
Structured English | Restricted English with sequence, selection and iteration to describe process logic.
""", r"""
**Example — library context diagram.** External entities: Member, Librarian. Flows: Member → *book request* → [0 Library System] → *issue slip* → Member; Librarian → *new book details* → system.

**Example — level-1 processes.** 1.0 Register member · 2.0 Issue book · 3.0 Return book; stores D1 Members, D2 Books, D3 Loans.

**Example — data dictionary.** `member = @member_id + name + address + [student | staff] + {phone}`

**Example — Structured English.**
```
IF member has fewer than 3 books AND no overdue fine
   THEN issue book
ELSE reject request
```
""", """
Notation | Gane & Sarson data store symbol? | Open-ended rectangle.
DFD rules | Can data flow from one store to another directly? | No — needs a process.
Errors in DFDs | Process with inputs but no outputs? | Black hole.
Data dictionary symbols | Meaning of { } / ( ) / [ | ] ? | Iteration / optional / selection.
Decision tables | Rules for n conditions? | 2ⁿ.
Planning charts | Critical path is? / PERT expected time? | Longest path / (a + 4m + b)/6.
""")

X("s-design", """
System design | Translating requirements into a specification of how the system will work.
Input design | Designing forms/screens and validation to capture data accurately.
Output design | Designing reports and screens that deliver information.
Coupling | Degree of interdependence between modules (lower is better).
Cohesion | Degree to which a module’s elements belong together (higher is better).
Validation check | Automatic test on input data (range, format, check digit …).
Turnaround document | Output that returns later as input (e.g. a bill stub).
""", r"""
**Example — validations for an exam form.**
Roll number: **format** (8 digits) + **check digit** · Date of birth: **range** (age 21–40) · Category: **existence** (GEN/OBC/SC/ST/EWS) · All mandatory fields: **completeness**.

**Example — coupling.**
`calcTax(salary)` → data coupling (good) · `printReport(empRecord)` using only the name → stamp coupling · `process(data, flag)` where flag decides what to do → control coupling · modules sharing global variables → common coupling.

**Example — cohesion.** `computeGrossPay()` doing one job → functional · `initialise()` that opens files, sets counters, clears screen → temporal · `utils` with unrelated helpers → coincidental.

**Example — check digit (modulus 11).** Code 2-3-5, weights 4-3-2 → 8 + 9 + 10 = 27 → 27 mod 11 = 5 → check digit 11 − 5 = **6** → full code **2356**.
""", """
Coupling ranking | Best / worst coupling? | Data best; content worst.
Cohesion ranking | Best / worst cohesion? | Functional best; coincidental worst.
Identify the type | Modules share global data — which coupling? | Common.
Validation checks | Detects transposed digits? | Check digit.
Report & form types | Report listing only out-of-limit items? | Exception report.
""")

X("s-ood", """
Object | Instance with state (attributes) and behaviour (methods).
Class | Blueprint describing a set of similar objects.
UML | Unified Modeling Language — standard notation for OO analysis and design (OMG).
Use case | A sequence of actions the system performs to give value to an actor.
Actor | External user or system that interacts with the system.
Association / aggregation / composition | Relationship / weak has-a / strong has-a (part dies with whole).
Generalisation | Is-a relationship (inheritance).
""", r"""
**Example — class diagram (text).**
```
Account                       SavingsAccount  --▷  Account   (generalisation)
-------------------           Bank ◆—— Branch               (composition)
- accNo : int                 Department ◇—— Professor      (aggregation)
- balance : double            Customer —— Account  1..*     (association)
+ deposit(amt : double)
+ getBalance() : double
```

**Example — use cases for an exam portal.** Actor *Candidate*: Register, Apply, Download admit card. *Apply* `<<include>>` *Pay fee* (always); *Apply* is extended by *Apply for scribe* `<<extend>>` (optional).
""", """
Diagram classification | Which is a behavioural diagram? | Use case, sequence, activity, state.
Notation | Filled diamond means? / ‘−’ means? | Composition / private.
Use-case relations | Mandatory reused behaviour? | <<include>>.
Methodology founders | OMT was developed by? | Rumbaugh.
Diagram purpose | Which diagram shows hardware nodes? | Deployment.
""")

X("s-se", """
Software engineering | Systematic, disciplined, measurable approach to developing and maintaining software.
SRS | Software Requirements Specification document (IEEE 830).
Functional requirement | What the system must do.
Non-functional requirement | Quality constraints (performance, security, usability).
COCOMO | Boehm’s model estimating effort from size in KLOC.
Function point | Size measure based on inputs, outputs, inquiries and files.
Cyclomatic complexity | Number of independent paths in a program: E − N + 2P.
CMM | Capability Maturity Model — 5 levels of process maturity.
""", r"""
**Example — cyclomatic complexity.**
```java
if (a > b) {          // decision 1
   while (i < n) {    // decision 2
      i++;
   }
} else if (a == b) {  // decision 3
   x = 0;
}
```
3 decisions → V(G) = 3 + 1 = **4** independent paths → at least 4 test cases for basis-path testing.

**Example — COCOMO organic.** 32 KLOC → E = 2.4 × 32¹·⁰⁵ ≈ **91 person-months**; Tdev = 2.5 × 91⁰·³⁸ ≈ **13.9 months**.

**Example — requirements.** “The portal shall generate an admit card” → functional. “Pages shall load within 2 seconds for 10,000 users” → non-functional.
""", """
Estimation formulas | COCOMO organic coefficients? | 2.4, 1.05 (time exponent 0.38).
Cyclomatic complexity | V(G) for E = 12, N = 10? | E − N + 2.
CMM levels | Level 3 is? | Defined.
Requirements | Response time is which type? | Non-functional.
People & laws | Brooks’ law? Who proposed FP? | Adding people delays a late project; Albrecht.
""")

X("s-testing", """
Testing | Executing software to find defects.
Verification | Checking that the product is built correctly according to specification (reviews).
Validation | Checking that the right product is built for user needs (testing).
Black-box testing | Tests based on requirements without seeing code.
White-box testing | Tests based on internal code structure.
Regression testing | Re-running tests after changes to catch new bugs.
Stub / driver | Dummy called module (top-down) / dummy calling module (bottom-up).
Maintenance | Modifying software after delivery (corrective, adaptive, perfective, preventive).
""", r"""
**Example — equivalence partitioning + BVA for “age 18 to 60”.**
Classes: < 18 (invalid), 18–60 (valid), > 60 (invalid) → test 10, 35, 70.
Boundary values: **17, 18, 60, 61** (some books also add 19 and 59).

**Example — maintenance type.**
Fixing a wrong tax calculation → corrective · Updating for new GST rates → adaptive · Adding a dashboard → perfective · Refactoring old code → preventive.

**Example — integration.** Top-down: main module tested first with **stubs** for lower modules; bottom-up: lowest modules tested first with **drivers**.
""", """
V&V | ‘Are we building the product right?’ is? | Verification.
Technique classification | BVA is black-box or white-box? | Black-box.
Test case design | Boundary values for 1–100? | 0, 1, 100, 101.
Integration aids | Top-down testing needs? | Stubs.
Testing levels | Alpha vs beta testing? | Developer site vs user site.
Maintenance & conversion | Adding new features is? Safest changeover? | Perfective; parallel.
""")

X("s-coding", """
Structured programming | Programming with only sequence, selection and iteration; no arbitrary goto.
Pseudocode | Informal, language-independent description of an algorithm.
Walkthrough | Informal review led by the author.
Inspection | Formal review with moderator, checklist and defect log (Fagan).
Internal documentation | Comments and headers inside the code.
External documentation | Manuals, design documents, user guides.
CASE tool | Computer-aided software engineering tool (upper = analysis/design, lower = coding/testing).
""", r"""
**Example — pseudocode for result processing.**
```
FOR each student
   total ← sum of marks
   IF total ≥ 40% of maximum THEN result ← "PASS"
   ELSE result ← "FAIL"
   PRINT roll, total, result
END FOR
```

**Example — good vs poor coding.**
Poor: `int x = a * 0.18;` · Good: `final double GST_RATE = 0.18; double gst = price * GST_RATE;` (named constant, meaningful names).

**Example — documentation set for a payroll system.** SRS + design doc (system), user manual + help (user), run book with month-end backup steps (operations), code comments (internal).
""", """
Structured constructs | Three basic constructs of structured programming? | Sequence, selection, iteration.
Review types | Most formal review? | Inspection.
Documentation types | User manual belongs to? | User documentation.
Design representation | N-S chart / PDL represent? | Procedural logic.
CASE tools | DFD drawing tool is upper or lower CASE? | Upper.
""")

X("p-internet", """
Internet | Global network of networks using TCP/IP.
World Wide Web | System of linked hypertext documents accessed via HTTP.
URL | Uniform Resource Locator — address of a web resource.
Web browser | Client software that requests and renders web pages.
Web server | Software that serves web pages (Apache, IIS, Tomcat).
HTML | Markup language for structuring web pages.
XML | Extensible markup language for storing/transporting data with custom tags.
""", r"""
**Example — URL parts.** `https://rpsc.rajasthan.gov.in:443/results?year=2026#top`
Scheme `https` · Host `rpsc.rajasthan.gov.in` · Port `443` · Path `/results` · Query `year=2026` · Fragment `top`.

**Example — HTML form.**
```html
<form action="/apply" method="post">
  <input type="text" name="name" required>
  <input type="email" name="email">
  <button type="submit">Apply</button>
</form>
```
POST keeps the data out of the URL; GET would send `/apply?name=…&email=…`.

**Example — XML.**
```xml
<student roll="101"><name>Asha</name><marks>92</marks></student>
```
""", """
Basics & history | Who invented the WWW? | Tim Berners-Lee, CERN, 1989.
URL & HTTP | Part after ‘?’ is? / GET vs POST | Query string.
HTML tags | Tag for hyperlink? | <a>.
XML | XML tags are predefined? | No — user-defined.
Client vs server side | Which runs in the browser? | JavaScript.
""")

X("p-java", """
Bytecode | Platform-independent intermediate code (.class) produced by javac.
JVM | Java Virtual Machine — executes bytecode on a particular platform.
JRE / JDK | Runtime (JVM + libraries) / development kit (JRE + tools).
Primitive type | Built-in value type: byte, short, int, long, float, double, char, boolean.
Type casting | Converting one type to another; widening is automatic, narrowing needs a cast.
Literal | Fixed value in code: 10, 3.5f, 'A', "text", true.
Garbage collection | Automatic freeing of memory of unreachable objects.
""", r"""
**Example — program flow.** `javac Marks.java` → `Marks.class` (bytecode) → `java Marks` → JVM loads, verifies and runs it on Windows, Linux or Mac unchanged.

**Example — output prediction.**
```java
int a = 7, b = 2;
System.out.println(a / b);        // 3   (integer division)
System.out.println(a % b);        // 1
System.out.println((double) a / b); // 3.5
System.out.println(1 + 2 + "A" + 1 + 2); // 3A12
char c = 'A'; c += 2;             // 'C'
System.out.println(-7 / 2 + " " + -7 % 2); // -3 -1
```

**Example — loops.**
```java
int sum = 0;
for (int i = 1; i <= 5; i++) sum += i;   // 15
int i = 10;
do { i++; } while (i < 5);               // runs once → i = 11
```
""", """
Output of a snippet | What does System.out.println(10 + 20 + "Java") print? | Evaluate left to right.
Data types | Size of char? Range of byte? | 16 bits; −128 to 127.
Compile vs runtime errors | byte b = 10; b = b + 1; | Compile error — int result.
Platform independence | Why is Java platform independent? | Bytecode + JVM.
Keywords | Which is reserved but unused? | goto, const.
Operators | Value of -8 >> 1 / 8 >>> 1? | -4 / 4.
""")

X("p-oop", """
Class | Template defining fields and methods.
Object | Instance of a class created with new.
Encapsulation | Hiding data behind methods (private fields + public getters/setters).
Inheritance | A subclass acquires members of a superclass (extends).
Polymorphism | One name, many forms: overloading (compile time) and overriding (run time).
Abstraction | Showing essential features, hiding details (abstract classes, interfaces).
Constructor | Special method with the class name, no return type, called on object creation.
Coupling / cohesion | Inter-class dependency (keep low) / focus within a class (keep high).
""", r"""
**Example — overloading vs overriding.**
```java
class Shape {
    double area() { return 0; }
}
class Rect extends Shape {
    double l, b;
    Rect(double l, double b) { this.l = l; this.b = b; }
    @Override double area() { return l * b; }          // overriding
    double area(double scale) { return l * b * scale; } // overloading
}
Shape s = new Rect(3, 4);
System.out.println(s.area());   // 12.0  — Rect’s version chosen at run time
```

**Example — constructor chaining order.**
```java
class A { A() { System.out.print("A "); } }
class B extends A { B() { System.out.print("B "); } }
new B();   // prints: A B
```

**Example — interface.**
```java
interface Payable { double pay(); }
class Employee implements Payable { public double pay() { return 50000; } }
```
""", """
Pillar identification | Wrapping data and methods together is? | Encapsulation.
Overloading vs overriding | Which is run-time polymorphism? | Overriding.
Constructor rules | Return type of a constructor? Order of execution? | None; parent first.
Abstract class vs interface | Can an interface have constructors? | No.
Access modifiers | Accessible in same package + subclasses elsewhere? | protected.
Output with inheritance | What prints for new B()? | Trace constructors top-down.
""")

X("p-exceptions", """
Exception | Event that disrupts normal flow at run time.
Checked exception | Must be caught or declared (IOException, SQLException).
Unchecked exception | RuntimeException and its subclasses; not forced by compiler.
Error | Serious problem not meant to be caught (OutOfMemoryError).
try–catch–finally | Block to attempt code, handle exceptions, and always clean up.
throw / throws | Raise an exception / declare that a method may raise it.
Thread | Independent path of execution within a program.
Synchronization | Allowing only one thread at a time into a critical section.
""", r"""
**Example — flow of control.**
```java
try {
    System.out.print("1 ");
    int x = 5 / 0;
    System.out.print("2 ");
} catch (ArithmeticException e) {
    System.out.print("3 ");
} finally {
    System.out.print("4 ");
}
System.out.print("5");
// Output: 1 3 4 5
```

**Example — custom exception.**
```java
class InvalidAgeException extends Exception {
    InvalidAgeException(String m) { super(m); }
}
void check(int age) throws InvalidAgeException {
    if (age < 21) throw new InvalidAgeException("Too young");
}
```

**Example — thread.**
```java
class Task implements Runnable { public void run() { System.out.println("working"); } }
new Thread(new Task()).start();
```
""", """
Output with try/catch/finally | What is printed? | finally runs whether or not an exception occurs.
Checked vs unchecked | Which is checked? | IOException.
Exception names | Integer.parseInt("abc") throws? | NumberFormatException.
Keywords | throw vs throws | Statement vs declaration.
Threads | start() vs run(); wait() belongs to? | New thread vs same thread; Object.
Collections | Which allows duplicates? Which is sorted? | List; TreeSet/TreeMap.
""")

X("p-io", """
Stream | Sequence of data flowing from a source or to a destination.
Byte stream | Reads/writes 8-bit bytes (InputStream/OutputStream).
Character stream | Reads/writes 16-bit Unicode chars (Reader/Writer).
Buffering | Reading/writing in chunks to reduce I/O calls.
Serialization | Converting an object into a byte stream to save or send it.
Deserialization | Rebuilding an object from a byte stream.
transient | Field modifier that excludes a field from serialization.
""", r"""
**Example — write then read a file.**
```java
try (PrintWriter pw = new PrintWriter(new FileWriter("marks.txt"))) {
    pw.println("101,Asha,92");
}
try (BufferedReader br = new BufferedReader(new FileReader("marks.txt"))) {
    String line = br.readLine();          // "101,Asha,92"
    String[] f = line.split(",");         // f[1] = "Asha"
}
```

**Example — serialization.**
```java
class Student implements Serializable {
    int roll; String name; transient String password;  // password not saved
}
new ObjectOutputStream(new FileOutputStream("s.ser")).writeObject(st);
```

**Example — keyboard input.** `Scanner sc = new Scanner(System.in); int n = sc.nextInt();`
""", """
Stream class identification | Class to read lines of text? | BufferedReader.
Byte vs char streams | Reader/Writer handle? | Characters.
Serialization | Marker interface? Field skipped? | Serializable; transient.
Bridges & wrappers | Byte to character bridge? | InputStreamReader.
Exceptions in I/O | File not found throws? | FileNotFoundException.
""")

X("p-applet", """
Applet | Small Java program embedded in a web page, run by a browser JVM or appletviewer.
Sandbox | Security restriction that stops untrusted applets from accessing local resources.
AWT | Abstract Window Toolkit — heavyweight GUI components using native peers.
Swing | Lightweight, pure-Java GUI toolkit (JFrame, JButton …).
Layout manager | Object that arranges components in a container.
Event | Object describing a user action (click, key press).
Listener | Interface whose methods are called when an event occurs.
""", r"""
**Example — life-cycle trace.** Open page → `init()` → `start()` → `paint()`; switch tab → `stop()`; come back → `start()` → `paint()`; close browser → `stop()` → `destroy()`.

**Example — button with listener (Swing).**
```java
JFrame f = new JFrame("Demo");
JButton b = new JButton("Click");
b.addActionListener(e -> System.out.println("Clicked"));
f.add(b);                 // goes to CENTER of BorderLayout
f.setSize(300, 200);
f.setVisible(true);
```

**Example — applet parameter.**
```html
<applet code="Greet.class" width="300" height="80">
  <param name="user" value="Ravi">
</applet>
```
`String u = getParameter("user");  // "Ravi"`
""", """
Life cycle | Which method is called once at load? Order of methods? | init → start → paint → stop → destroy.
Repaint chain | repaint() calls? | update() → paint().
Layouts | Default layout of Frame / Panel? | BorderLayout / FlowLayout.
AWT vs Swing | Which is lightweight? | Swing.
Events | Method of ActionListener? | actionPerformed().
""")

X("p-servlet", """
Servlet | Java class that runs in a web container to handle HTTP requests.
Web container | Runtime (e.g. Tomcat) that manages servlet life cycle, threads and requests.
HttpServletRequest / Response | Objects for reading the request and building the response.
ServletConfig | Per-servlet configuration (init parameters).
ServletContext | Application-wide shared object.
Session tracking | Maintaining user state across stateless HTTP requests.
RequestDispatcher | Forwards or includes a request to another resource on the server.
""", r"""
**Example — read form, use session.**
```java
protected void doPost(HttpServletRequest req, HttpServletResponse res) throws IOException {
    String user = req.getParameter("user");
    HttpSession s = req.getSession();
    s.setAttribute("user", user);
    res.sendRedirect("dashboard.jsp");
}
```

**Example — forward vs redirect.**
`req.getRequestDispatcher("result.jsp").forward(req, res);` → same request, URL unchanged, attributes kept.
`res.sendRedirect("result.jsp");` → browser makes a new request, URL changes, request attributes lost.

**Example — counting visits with a cookie.**
`Cookie c = new Cookie("visits", "5"); c.setMaxAge(3600); res.addCookie(c);`
""", """
Life cycle | Method called once at start? for every request? | init(); service().
Objects & scope | Object shared by the whole application? | ServletContext.
Session tracking | Which is not a session-tracking technique? | Know the 4: cookies, URL rewriting, hidden fields, HttpSession.
Forward vs redirect | Which keeps the same request? | forward().
Deployment | Deployment descriptor file? | WEB-INF/web.xml.
""")

X("p-jsp", """
JSP | JavaServer Pages — HTML with embedded Java, translated into a servlet.
Directive | Instruction to the container at translation time (<%@ page/include/taglib %>).
Scriptlet | Java code block inside <% %>.
Expression | <%= %> — value printed into the page.
Declaration | <%! %> — fields/methods of the generated servlet.
Implicit objects | Objects available without declaration (request, response, out, session …).
JavaBean | Reusable class with private properties, getters/setters and a no-arg constructor.
""", r"""
**Example — what goes where in the generated servlet.**
```jsp
<%! int count = 0; %>          <%-- becomes a field --%>
<% count++; %>                 <%-- inside _jspService() --%>
Visits: <%= count %>           <%-- out.print(count) --%>
```

**Example — bean with a form.**
```jsp
<jsp:useBean id="stu" class="com.rpsc.Student" scope="request"/>
<jsp:setProperty name="stu" property="*"/>   <%-- copies matching form fields --%>
Name: <jsp:getProperty name="stu" property="name"/>
```

**Example — JSTL & EL.**
```jsp
<c:forEach var="s" items="${students}">
  ${s.roll} — ${s.name}<br>
</c:forEach>
```
""", """
Syntax recognition | Which tag is a declaration / expression? | <%! %> / <%= %>.
Implicit objects | How many? Which only in error pages? | 9; exception.
Include types | Static vs dynamic include? | Directive vs <jsp:include>.
Life cycle | Method you can’t override? | _jspService().
Beans & actions | Action to create a bean? | <jsp:useBean>.
Scopes | Widest scope? | application.
""")

X("p-rmi", """
RMI | Remote Method Invocation — calling methods on objects in another JVM.
Remote interface | Interface extending java.rmi.Remote; its methods throw RemoteException.
Stub | Client-side proxy that marshals calls to the remote object.
Skeleton | Server-side helper that unmarshals calls (not needed since Java 1.2).
RMI registry | Naming service where remote objects are bound (default port 1099).
Marshalling | Converting parameters/results into a byte stream for transmission.
JDBC | Java API for connecting to and querying relational databases.
""", r"""
**Example — RMI steps.**
1. Define `interface Calc extends Remote { int add(int a, int b) throws RemoteException; }`
2. Implement `class CalcImpl extends UnicastRemoteObject implements Calc`.
3. Start `rmiregistry`, bind: `Naming.rebind("Calc", new CalcImpl());`
4. Client: `Calc c = (Calc) Naming.lookup("rmi://server/Calc"); c.add(2, 3);` → **5**.

**Example — JDBC with PreparedStatement.**
```java
Connection con = DriverManager.getConnection("jdbc:mysql://localhost/rpsc", "u", "p");
PreparedStatement ps = con.prepareStatement("SELECT name FROM student WHERE roll = ?");
ps.setInt(1, 101);
ResultSet rs = ps.executeQuery();
while (rs.next()) System.out.println(rs.getString("name"));
con.close();
```
""", """
RMI components | Client-side proxy? Default registry port? | Stub; 1099.
RMI rules | Remote methods must throw? | RemoteException.
JDBC steps | Order of JDBC steps? | Load driver → connect → statement → execute → process → close.
Statement types | Precompiled, prevents SQL injection? / stored procedure? | PreparedStatement / CallableStatement.
Driver types | Pure Java thin driver is type? | 4.
""")

X("p-dotnet", """
.NET Framework | Microsoft platform for building and running applications in many languages.
CLR | Common Language Runtime — executes managed code (JIT, GC, security).
MSIL / CIL | Intermediate language produced by .NET compilers.
CTS | Common Type System — type rules shared by all .NET languages.
CLS | Common Language Specification — subset of rules for language interoperability.
Assembly | Compiled unit (.dll/.exe) with IL code, metadata and manifest.
Managed code | Code executed under the CLR.
Event-driven programming | Program flow decided by user/system events handled by event handlers.
""", r"""
**Example — compile & run.** `Program.cs` (C#) → C# compiler → `Program.exe` containing **MSIL** + metadata → at run time the **CLR’s JIT** turns MSIL into native code.

**Example — event handler (Windows Forms, C#).**
```csharp
private void btnSubmit_Click(object sender, EventArgs e)
{
    lblResult.Text = "Hello " + txtName.Text;
}
```
Double-clicking the button in the designer creates this handler and wires it to the **Click** event.

**Example — ADO.NET.**
```csharp
SqlCommand cmd = new SqlCommand("SELECT COUNT(*) FROM Student", con);
int n = (int) cmd.ExecuteScalar();
```
""", """
Architecture terms | Execution engine of .NET? | CLR.
Intermediate code | .NET code is first compiled to? | MSIL/CIL.
Interoperability | CTS vs CLS? | Types vs language rules.
Assemblies | Shared assemblies are stored in? | GAC.
ADO.NET | Disconnected data object? ExecuteScalar returns? | DataSet; one value.
IDE | Window to set control properties? | Properties window.
""")

X("p-arrays", """
Array | Fixed-size, indexed collection of elements of one type.
Index | Position of an element, starting at 0.
Multidimensional array | Array of arrays (matrix), e.g. int[3][4].
Jagged array | 2-D array whose rows have different lengths.
String | Immutable sequence of characters (java.lang.String).
Vector | Growable, synchronized array-based list in java.util.
Base class | Superclass from which another class is derived.
""", r"""
**Example — matrix sum of diagonal.**
```java
int[][] m = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
int d = 0;
for (int i = 0; i < m.length; i++) d += m[i][i];   // 1 + 5 + 9 = 15
```

**Example — reverse a string and count vowels.**
```java
String s = "RAJASTHAN";
String r = new StringBuilder(s).reverse().toString();   // "NAHTSAJAR"
int v = 0;
for (char c : s.toCharArray()) if ("AEIOU".indexOf(c) >= 0) v++;   // 3
```

**Example — Vector growth.** New Vector: capacity 10; add an 11th element → capacity **20**; `size()` = 11.

**Example — array of strings sorted.** `{"Kota","Ajmer","Jaipur"}` → `Arrays.sort` → **Ajmer, Jaipur, Kota**.
""", """
Array basics | arr.length vs str.length()? | Field vs method.
2-D arrays | m.length / m[0].length for new int[3][4]? | 3 / 4.
Output tracing | Value of a[2] after this loop? | Track index from 0.
String methods | substring / indexOf / split results? | End index excluded; 0-based.
Vector vs ArrayList | Which is synchronized? Growth rate? | Vector; doubles.
Exceptions | Index out of range throws? | ArrayIndexOutOfBoundsException.
""")
