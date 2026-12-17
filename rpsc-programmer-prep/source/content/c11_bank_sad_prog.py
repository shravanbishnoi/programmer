from lib import *

mcqs("s-concepts", [
 ("A subsystem’s boundary separates it from its:", "Inputs | Environment | Outputs | Feedback", 1, "Boundary defines what is inside the system."),
 ("Negative feedback in a system tends to:", "Amplify deviations | Reduce deviations and stabilise | Stop the system | Add inputs", 1, "Corrective control."),
 ("Entropy in systems theory refers to:", "Order | Tendency towards disorder/decay | Speed | Profit", 1, "Systems decay without maintenance."),
 ("An expert system mainly consists of:", "Knowledge base and inference engine | Compiler and linker | Router and switch | Spreadsheet and chart", 0, "Plus user interface."),
 ("MIS mainly produces:", "Real-time transactions | Structured periodic reports for middle management | Strategic forecasts only | Games", 1, "Summary and exception reports."),
 ("Which fact-finding technique is best for collecting data from many geographically spread users?", "Interview | Questionnaire | Observation | Prototyping", 1, "Questionnaires scale."),
 ("Interviews are most useful for:", "Large populations | In-depth information and opinions | Statistical sampling only | Measuring speed", 1, "Rich qualitative data."),
 ("Sampling of existing documents is called:", "Record review | Observation | JAD | Brainstorming", 0, "Record inspection."),
 ("A system that cannot be precisely predicted is:", "Deterministic | Probabilistic | Closed | Physical", 1, "Probabilistic."),
 ("ERP stands for:", "Enterprise Resource Planning | External Resource Program | Enterprise Report Processing | Electronic Records Plan", 0, "Integrated business system."),
])

mcqs("s-sdlc", [
 ("The phase producing the SRS document is:", "Design | Requirement analysis | Testing | Maintenance", 1, "Analysis phase."),
 ("A throwaway prototype is:", "Delivered as the final product | Discarded after clarifying requirements | Used for testing only | A database", 1, "Built to learn, then discarded."),
 ("Evolutionary prototyping:", "Throws away the prototype | Refines the prototype into the final system | Never involves users | Is waterfall", 1, "Grows into the product."),
 ("Major drawback of the waterfall model:", "Too flexible | Difficult to accommodate changing requirements | No documentation | Too many iterations", 1, "Late feedback."),
 ("Which model is a ‘meta-model’ that can include others?", "Waterfall | Spiral | V-model | Build-and-fix", 1, "Spiral can use waterfall or prototyping in loops."),
 ("Agile Manifesto values:", "Processes over individuals | Working software over comprehensive documentation | Contract negotiation over collaboration | Following a plan over responding to change", 1, "One of four values."),
 ("In Scrum, the person who manages the product backlog is the:", "Scrum master | Product owner | Developer | Tester", 1, "Product owner."),
 ("Daily stand-up meetings are part of:", "Waterfall | Scrum | Spiral | V-model", 1, "Daily scrum."),
 ("RAD relies heavily on:", "Manual coding | Reusable components and CASE tools | Long phases | No users", 1, "Speed via reuse."),
 ("Code-and-fix model is suitable for:", "Large critical systems | Small throwaway programs | Banking | Defence", 1, "No process."),
 ("Component-based development emphasises:", "Writing everything from scratch | Reuse of pre-built components | Only testing | Only documentation", 1, "Reuse."),
 ("Implementation phase in SAD includes:", "Requirement gathering | Installation, data conversion and user training | Feasibility | DFD drawing", 1, "Putting the system into operation."),
])

mcqs("s-feasibility", [
 ("Whether the organisation has the hardware, software and skilled staff is:", "Economic feasibility | Technical feasibility | Legal feasibility | Schedule feasibility", 1, "Technical."),
 ("Whether the project can be completed within the deadline is:", "Schedule feasibility | Operational feasibility | Technical feasibility | Social feasibility", 0, "Time feasibility."),
 ("Resistance from users to a new system relates to:", "Technical feasibility | Operational (behavioural) feasibility | Economic feasibility | Legal feasibility", 1, "Behavioural aspect."),
 ("Salary of staff to operate a new system is a:", "One-time cost | Recurring (operating) cost | Benefit | Sunk cost", 1, "Ongoing."),
 ("Purchase of servers for a project is a:", "Recurring cost | One-time (capital) cost | Intangible benefit | Tangible benefit", 1, "Capital expense."),
 ("ROI is calculated as:", "Cost / benefit | (Net benefit / cost) × 100 | Benefit − cost | Cost × years", 1, "Percentage return."),
 ("Discounting future cash flows accounts for:", "Inflation only | Time value of money | Taxes | Depreciation only", 1, "A rupee today is worth more."),
 ("The document prepared at the end of the feasibility study is:", "SRS | Feasibility report | Test plan | User manual", 1, "Recommends go / no-go."),
 ("Reduction in clerical errors is a:", "Cost | Tangible benefit | Intangible benefit only | Liability", 1, "Measurable saving (tangible)."),
])

mcqs("s-tools", [
 ("In Gane & Sarson notation, a data store is drawn as:", "Circle | Open-ended rectangle | Square | Diamond", 1, "Open-ended rectangle."),
 ("In a DFD, a source or sink of data outside the system is a(n):", "Process | Data store | External entity (terminator) | Data flow", 2, "External entity."),
 ("A data flow from an external entity directly to a data store is:", "Valid | Invalid — must pass through a process | Valid only at level 0 | Required", 1, "Only processes move data into stores."),
 ("A process that produces outputs with no inputs is called a:", "Black hole | Miracle (spontaneous generation) | Grey hole | Sink", 1, "Miracle."),
 ("A process whose outputs cannot be produced from its inputs is a:", "Grey hole | Black hole | Miracle | Bubble", 0, "Grey hole."),
 ("Physical DFD differs from logical DFD because it shows:", "What the system does | How it is implemented (people, devices, files) | Only data stores | Only entities", 1, "Implementation details."),
 ("Decision tables are better than decision trees when:", "Few conditions | Many conditions and combinations must be checked for completeness | Users dislike tables | Logic is sequential", 1, "Completeness checks."),
 ("Structured English uses:", "Programming syntax | Restricted English with sequence, decision and repetition | Diagrams | Tables only", 1, "Keywords like IF, THEN, DO WHILE."),
 ("In a Gantt chart, activities are shown as:", "Nodes | Horizontal bars against time | Circles | Arrows only", 1, "Bars on a timeline."),
 ("In PERT, the expected time with optimistic a, most likely m, pessimistic b is:", "(a + m + b)/3 | (a + 4m + b)/6 | (a + 2m + b)/4 | m", 1, "Beta distribution estimate."),
 ("Slack (float) of an activity on the critical path is:", "Maximum | Zero | Negative always | Equal to duration", 1, "No slack on critical path."),
 ("A data dictionary entry for a data element normally includes:", "Name, aliases, type, length, allowed values | Only the name | Source code | Test cases", 0, "Full description."),
 ("Context diagram contains how many processes?", "Zero | Exactly one | Two | As many as needed", 1, "One process for the whole system."),
 ("PERT, as opposed to CPM, handles:", "Deterministic times | Uncertain (probabilistic) activity times | Costs only | Resources only", 1, "CPM uses fixed times."),
])

mcqs("s-design", [
 ("When one module directly modifies data inside another module it is:", "Data coupling | Content coupling | Stamp coupling | Control coupling", 1, "Worst coupling."),
 ("Passing a flag that tells another module what to do is:", "Data coupling | Control coupling | Common coupling | External coupling", 1, "Control coupling."),
 ("Modules sharing an externally imposed data format/protocol show:", "External coupling | Data coupling | Content coupling | Stamp coupling", 0, "External coupling."),
 ("Elements performing operations on the same data show:", "Communicational cohesion | Logical cohesion | Temporal cohesion | Coincidental cohesion", 0, "Communicational."),
 ("Output of one element is input to the next (like an assembly line):", "Procedural cohesion | Sequential cohesion | Functional cohesion | Logical cohesion", 1, "Sequential."),
 ("A module performing a category of similar tasks selected by a flag (e.g. all input routines):", "Logical cohesion | Functional cohesion | Temporal cohesion | Procedural cohesion", 0, "Logical cohesion."),
 ("Information hiding was proposed by:", "Parnas | Codd | Boehm | Dijkstra", 0, "David Parnas, 1972."),
 ("Number of modules directly called by a module is its:", "Fan-in | Fan-out | Depth | Width", 1, "Fan-out."),
 ("Number of modules that call a given module is its:", "Fan-in | Fan-out | Span | Scope", 0, "High fan-in = reuse."),
 ("Range check validates that a value:", "Has correct format | Lies within allowed limits | Exists in a file | Matches a check digit", 1, "e.g. age 18–60."),
 ("Ensuring all required fields are filled is a:", "Format check | Completeness (presence) check | Range check | Consistency check", 1, "Presence check."),
 ("A document listing only items that need attention (e.g. low stock) is a(n):", "Detailed report | Exception report | Summary report | Turnaround document", 1, "Exception report."),
 ("GUI design principle ‘consistency’ means:", "Every screen looks different | Same actions behave and appear the same everywhere | Many colours | Long menus", 1, "Predictability."),
 ("Mnemonic codes (e.g. DEL for Delhi) are an example of:", "Sequential codes | Significant / mnemonic coding | Block codes | Check digits", 1, "Meaningful abbreviations."),
 ("Block codes assign:", "Random numbers | Ranges of numbers to categories | Letters only | Check digits", 1, "e.g. 100–199 = sales."),
])

mcqs("s-ood", [
 ("A class diagram shows:", "Dynamic behaviour | Static structure: classes, attributes, operations, relationships | Deployment | Timing", 1, "Structural."),
 ("Visibility symbol ‘−’ in UML means:", "public | private | protected | package", 1, "+ public, − private, # protected, ~ package."),
 ("Visibility symbol ‘#’ in UML means:", "public | private | protected | package", 2, "Protected."),
 ("Multiplicity ‘0..*’ means:", "Exactly zero | Zero or more | At least one | Exactly one", 1, "Many, optional."),
 ("Which UML diagram shows states and transitions of an object?", "Activity | State machine | Sequence | Class", 1, "Statechart."),
 ("A collaboration (communication) diagram emphasises:", "Time ordering | Structural links between objects | Deployment | Packages", 1, "Sequence diagrams emphasise time."),
 ("Object Modeling Technique (OMT) was developed by:", "Rumbaugh | Booch | Jacobson | Coad", 0, "James Rumbaugh."),
 ("Use-case driven OOSE was developed by:", "Jacobson | Booch | Rumbaugh | Yourdon", 0, "Ivar Jacobson."),
 ("An actor in a use-case diagram represents:", "A class | A role external to the system | A database | A test case", 1, "User or external system."),
 ("Polymorphism in OOD allows:", "One interface, many implementations | Many classes with one object | Only inheritance | Data hiding", 0, "Same message, different behaviour."),
 ("Lifeline in a sequence diagram is drawn as:", "Solid box | Vertical dashed line | Diamond | Arrow", 1, "Dashed vertical line under an object."),
])

mcqs("s-se", [
 ("Software crisis refers to:", "Hardware shortage | Projects late, over budget and unreliable | Too many programmers | Internet outage", 1, "Motivated software engineering (1968 NATO conference)."),
 ("Brooks’ law states:", "Adding people to a late project makes it later | Software grows | Bugs cluster | Testing finds all bugs", 0, "The Mythical Man-Month."),
 ("Requirement traceability matrix links:", "Requirements to design, code and tests | Users to passwords | Modules to compilers | Costs to benefits", 0, "Forward and backward tracing."),
 ("Function point counting uses:", "Lines of code | External inputs, outputs, inquiries, internal and external files | Number of modules | Test cases", 1, "Five components."),
 ("Basic COCOMO embedded mode coefficients (a, b):", "(2.4, 1.05) | (3.0, 1.12) | (3.6, 1.20) | (2.5, 0.38)", 2, "Embedded mode."),
 ("COCOMO development time formula Tdev = 2.5 (E)^c; for organic mode c =", "0.38 | 0.35 | 0.32 | 1.05", 0, "Organic 0.38, semi-detached 0.35, embedded 0.32."),
 ("CMM level 2 is called:", "Initial | Repeatable | Defined | Managed", 1, "Repeatable."),
 ("CMM level where processes are measured and controlled quantitatively:", "2 | 3 | 4 | 5", 2, "Level 4 Managed."),
 ("Baseline in SCM is:", "A bug | A formally reviewed and agreed version that serves as a basis for further work | A tool | A test", 1, "Configuration baseline."),
 ("Risk exposure is calculated as:", "Probability × loss | Cost − benefit | Loss / probability | Effort × time", 0, "RE = P × L."),
 ("Coupling and cohesion are measures of:", "Testing | Design quality (modularity) | Cost | Speed", 1, "Modularity metrics."),
 ("Reliability metric MTBF equals:", "MTTF + MTTR | MTTF − MTTR | MTTR / MTTF | MTTF × MTTR", 0, "Mean time between failures."),
 ("Availability is:", "MTTF / (MTTF + MTTR) | MTTR / MTTF | MTBF × MTTR | 1 − MTTF", 0, "Uptime fraction."),
 ("Halstead’s software science measures are based on:", "Lines | Operators and operands | Function points | Decisions", 1, "n1, n2, N1, N2."),
 ("Ambiguity in an SRS is a problem because:", "It is too long | Different readers may interpret requirements differently | It has diagrams | It is complete", 1, "Each requirement must have one interpretation."),
])

mcqs("s-testing", [
 ("Testing can show:", "The absence of bugs | The presence of bugs, not their absence | Correctness proof | Nothing", 1, "Dijkstra’s observation."),
 ("Equivalence partitioning divides input data into:", "Bits | Classes expected to behave alike | Modules | Paths", 1, "Test one value per class."),
 ("For input range 1–100, the invalid equivalence classes are:", "<1 and >100 | 1–100 | 50 only | 0–100", 0, "Below and above range."),
 ("Statement coverage ensures:", "Every path executed | Every statement executed at least once | Every condition true and false | Every loop 0 times", 1, "Weakest structural criterion."),
 ("Branch (decision) coverage ensures each decision takes:", "Only true outcome | Both true and false outcomes | No outcome | Three outcomes", 1, "Stronger than statement coverage."),
 ("Testing performed by an independent group to check the complete integrated system:", "Unit testing | System testing | Integration testing | Debugging", 1, "System testing."),
 ("Performance, stress, volume, security and recovery tests are types of:", "Unit testing | System testing | Alpha testing | Debugging", 1, "Non-functional system tests."),
 ("Sandwich integration combines:", "Top-down and bottom-up | Big-bang and unit | Alpha and beta | Black and white box", 0, "Hybrid integration."),
 ("A stub is:", "A driver | A dummy called module used in top-down testing | A test case | A bug report", 1, "Replaces a lower-level module."),
 ("A driver is:", "A dummy calling program used in bottom-up testing | A stub | A compiler | A loader", 0, "Calls the module under test."),
 ("Debugging is:", "Finding the presence of errors | Locating and fixing the cause of known errors | Writing test cases | Releasing software", 1, "Follows testing."),
 ("Test oracle is:", "A database | A mechanism to determine expected output | A tester | A bug", 1, "Source of expected results."),
 ("Acceptance testing is done mainly by:", "Developers | Customers/users | Compilers | Testers only", 1, "User acceptance testing (UAT)."),
 ("Preventive maintenance aims to:", "Fix bugs | Improve future maintainability and prevent problems | Add features | Port to new OS", 1, "Re-engineering, refactoring."),
 ("Pilot conversion means:", "New system used at one location first | Both systems run together | Immediate cut-over everywhere | Module by module", 0, "Trial at a single site."),
 ("Phased conversion introduces the new system:", "All at once | Gradually, module by module | Only at one site | Never", 1, "Step by step."),
 ("Re-engineering consists of:", "Only coding | Reverse engineering followed by forward engineering | Testing | Deployment", 1, "Restructure an existing system."),
 ("Cause-effect graphing is a:", "White-box technique | Black-box technique | Debugging tool | Metric", 1, "Derives test cases from logical conditions."),
])

mcqs("p-internet", [
 ("HTML stands for:", "Hyper Text Markup Language | High Transfer Markup Language | Hyperlink Text Machine Language | Home Tool Markup Language", 0, "Markup for web pages."),
 ("The tag for the largest heading in HTML:", "<h6> | <h1> | <head> | <heading>", 1, "<h1>."),
 ("Which HTML tag creates a hyperlink?", "<link> | <a> | <href> | <url>", 1, "<a href=\"…\">."),
 ("Which attribute of <img> provides alternative text?", "title | alt | src | name", 1, "alt."),
 ("CSS is used for:", "Database queries | Presentation and styling of web pages | Server logic | Networking", 1, "Cascading Style Sheets."),
 ("XML tags are:", "Predefined | User-defined | Only lowercase | Not nested", 1, "Extensible."),
 ("A well-formed XML document must have:", "Exactly one root element | No attributes | A DTD always | Only numbers", 0, "Plus properly nested, closed tags."),
 ("Which protocol is used to browse web pages?", "FTP | HTTP/HTTPS | SMTP | SNMP", 1, "HTTP."),
 ("DOM represents an HTML document as a:", "Flat list | Tree of nodes | Table | Graph of servers", 1, "Document Object Model."),
 ("JavaScript is executed mainly by the:", "Web server | Browser | Database | Router", 1, "Client side (also Node.js on servers)."),
 ("Web 2.0 refers to:", "A new protocol | Interactive, user-generated content web | IPv6 | A browser", 1, "Blogs, wikis, social media."),
 ("Search engines index pages using programs called:", "Crawlers / spiders | Compilers | Routers | Applets", 0, "Web crawlers."),
])

mcqs("p-java", [
 ("Entry point of a Java application:", "start() | public static void main(String[] args) | init() | run()", 1, "main method."),
 ("Which is a valid identifier?", "2name | _name | class | my-name", 1, "Cannot start with digit, no hyphen, not a keyword."),
 ("Size of long in Java:", "32 bits | 64 bits | 16 bits | 128 bits", 1, "64 bits."),
 ("float f = 3.5; results in:", "Compiles | Compile error (needs 3.5f) | Runtime error | f = 3", 1, "Double literal can’t be assigned to float without cast."),
 ("Range of byte:", "0 to 255 | −128 to 127 | −256 to 255 | −127 to 128", 1, "8-bit signed."),
 ("Integer.MAX_VALUE + 1 evaluates to:", "Error | Integer.MIN_VALUE (overflow wraps) | 0 | Infinity", 1, "Silent wrap-around."),
 ("10.0 / 0 in Java gives:", "ArithmeticException | Infinity | 0 | NaN", 1, "Floating-point division by zero gives Infinity."),
 ("0.0 / 0 in Java gives:", "0 | Infinity | NaN | Exception", 2, "Not a Number."),
 ("Which operator has the highest precedence?", "+ | * | () | =", 2, "Parentheses."),
 ("Which keyword creates an object?", "create | new | make | object", 1, "new."),
 ("javac converts:", ".class to .java | .java to .class | bytecode to machine code | jar to war", 1, "Compiler."),
 ("The JVM component that checks bytecode for illegal code:", "Class loader | Bytecode verifier | JIT | Garbage collector", 1, "Security."),
 ("JIT compiler improves performance by:", "Interpreting each time | Compiling frequently used bytecode into native code at run time | Removing classes | Compressing files", 1, "Just-in-time."),
 ("Which tool generates HTML documentation from comments?", "javap | javadoc | jdb | jar", 1, "javadoc (/** … */)."),
 ("Wrapper class for int:", "Int | Integer | Number | IntWrapper", 1, "Integer."),
 ("Automatic conversion of int to Integer is called:", "Unboxing | Autoboxing | Casting | Widening", 1, "Autoboxing (Java 5)."),
 ("A static method can directly access:", "Instance variables | Only static members | this | super", 1, "No instance context."),
 ("switch without break causes:", "Compile error | Fall-through to next case | Infinite loop | Exception", 1, "Executes subsequent cases."),
 ("Which is NOT a Java feature?", "Platform independent | Pointers for memory arithmetic | Garbage collection | Multithreading", 1, "Java has no pointer arithmetic."),
 ("Label used with break to exit an outer loop:", "goto outer | break outer; | exit outer | continue all", 1, "Labelled break."),
 ("Command-line arguments are received in:", "argv[] | String[] args | int args | Scanner", 1, "main(String[] args)."),
 ("char c = 'A' + 1; prints (System.out.println(c)):", "66 | B | A1 | Error", 1, "Constant expression fits char: 'B'."),
 ("System.out.println('A' + 1); prints:", "B | 66 | A1 | Error", 1, "char promoted to int."),
 ("Which is a final class in Java?", "Object | String | Thread | ArrayList", 1, "String is final."),
])

mcqs("p-oop", [
 ("A class that cannot be instantiated:", "final class | abstract class | static class | public class", 1, "Abstract."),
 ("A method with no body declared with ‘abstract’ must be in:", "Any class | An abstract class or interface | A final class | main", 1, "Abstract method requires abstract class."),
 ("Can a constructor be final?", "Yes | No | Only private | Only in interfaces", 1, "Constructors are not inherited, so final is meaningless and not allowed."),
 ("Can a constructor be private?", "No | Yes (e.g. Singleton) | Only in abstract class | Only if static", 1, "Restricts instantiation."),
 ("Dynamic method dispatch uses:", "Reference type | Actual object type at run time | Compiler choice | Package", 1, "Overridden method of the actual object runs."),
 ("Using super.show() inside a subclass calls:", "Subclass show() | Superclass show() | Static show() | Interface show()", 1, "Parent version."),
 ("Has-a relationship is implemented by:", "Inheritance | Composition/aggregation (object as field) | Interfaces only | Packages", 1, "Containment."),
 ("Is-a relationship is implemented by:", "Composition | Inheritance | Packages | Exceptions", 1, "extends/implements."),
 ("An interface can extend:", "One class | Multiple interfaces | A final class | Nothing", 1, "interface A extends B, C."),
 ("Which keyword stops a method from being overridden?", "static | final | private | abstract", 1, "final method."),
 ("Overloaded methods must differ in:", "Return type only | Parameter list | Access modifier | Name", 1, "Number/type/order of parameters."),
 ("Covariant return type means an overriding method can return:", "Any type | A subtype of the original return type | Only void | Only primitive", 1, "Since Java 5."),
 ("instanceof checks:", "Equality of values | Whether an object is of a given type | Memory size | Hash code", 1, "Type test."),
 ("Default access modifier (no keyword) gives access within:", "Class only | Same package | Everywhere | Subclasses everywhere", 1, "Package-private."),
 ("A static block runs:", "Every object creation | Once when the class is loaded | Never | At main end", 1, "Class initialisation."),
 ("An instance initializer block runs:", "Once per class | Each time an object is created, before the constructor body | Only in main | At class unloading", 1, "Per object."),
 ("Singleton pattern ensures:", "Many objects | Only one instance of a class | No objects | Two objects", 1, "Private constructor + static getInstance()."),
 ("Encapsulation is achieved mainly by:", "public fields | private fields with getters/setters | static methods | interfaces", 1, "Data hiding."),
 ("Inner class that has no name and is declared and instantiated at once:", "Static nested class | Anonymous inner class | Local class | Enum", 1, "Anonymous class."),
 ("Java supports which polymorphism through method overloading?", "Run-time | Compile-time (static) | Parametric only | None", 1, "Static binding."),
])

mcqs("p-exceptions", [
 ("StackOverflowError is caused typically by:", "Null reference | Infinite recursion | Divide by zero | File missing", 1, "Deep recursion."),
 ("Accessing a method on a null reference throws:", "NullPointerException | ClassCastException | IllegalStateException | IOException", 0, "NPE."),
 ("Invalid downcast throws:", "ClassCastException | ArithmeticException | NumberFormatException | InstantiationException", 0, "ClassCastException."),
 ("Which block must follow try (at least one)?", "catch or finally | only catch | only finally | else", 0, "try needs catch and/or finally."),
 ("Multiple exception types in one catch (Java 7):", ["catch (A, B e)", "catch (A | B e)", "catch (A & B e)", "catch (A or B e)"], 1, "Multi-catch with |."),
 ("Checked exceptions are checked at:", "Run time | Compile time | Load time | Never", 1, "Compiler enforces handling."),
 ("Error class represents:", "Recoverable conditions | Serious problems an application should not try to catch | Checked exceptions | Syntax errors", 1, "e.g. OutOfMemoryError."),
 ("Method to start a thread:", "run() | start() | init() | execute()", 1, "start() creates a new call stack and calls run()."),
 ("Thread.sleep(1000) pauses for:", "1000 seconds | 1 second | 1000 microseconds | 1 minute", 1, "Milliseconds."),
 ("join() makes the calling thread:", "Stop permanently | Wait until the other thread finishes | Start another thread | Sleep 1 s", 1, "Waits for completion."),
 ("Deadlock in threads occurs when:", "One thread sleeps | Two threads wait for locks held by each other | Threads finish early | Priority is 10", 1, "Circular wait."),
 ("Which collection does NOT allow duplicates?", "List | Set | ArrayList | Vector", 1, "Set."),
 ("Map stores:", "Single values | Key–value pairs | Only sorted lists | Characters", 1, "Keys map to values."),
 ("Iterator method to check for more elements:", "next() | hasNext() | more() | isEmpty()", 1, "hasNext()."),
 ("Which package contains the Scanner class?", "java.io | java.util | java.lang | java.text", 1, "java.util."),
 ("import java.util.*; imports:", "All sub-packages too | Classes of java.util only, not sub-packages | Nothing | Only Scanner", 1, "Wildcard is not recursive."),
])

mcqs("p-io", [
 ("Which class writes formatted text easily (println) to a file?", "FileInputStream | PrintWriter | DataInputStream | Reader", 1, "PrintWriter."),
 ("Reading binary primitive values (int, double) from a stream uses:", "BufferedReader | DataInputStream | FileReader | Scanner only", 1, "readInt(), readDouble()."),
 ("FileWriter(\"a.txt\", true) opens the file in:", "Read mode | Append mode | Overwrite mode | Binary mode", 1, "Second argument true = append."),
 ("To check whether a file exists:", "new File(path).exists() | File.check(path) | exists(path) | path.isFile", 0, "File.exists()."),
 ("Buffered streams improve performance by:", "Compressing data | Reducing the number of actual I/O operations | Encrypting | Using threads", 1, "Read/write in chunks."),
 ("Closing a stream is important to:", "Speed CPU | Release system resources and flush data | Delete file | Change mode", 1, "Avoid leaks."),
 ("Deserialization recreates an object from:", "Source code | A byte stream | A class file | XML only", 1, "readObject()."),
 ("Which exception is thrown when a file to open is not found?", "IOException | FileNotFoundException | EOFException | NullPointerException", 1, "FileNotFoundException (subclass of IOException)."),
])

mcqs("p-applet", [
 ("Applet class is in package:", "java.awt | java.applet | javax.swing | java.lang", 1, "java.applet.Applet."),
 ("Swing applet class:", "Applet | JApplet | SwingApplet | JFrame", 1, "javax.swing.JApplet."),
 ("drawString() is a method of:", "Applet | Graphics | String | Component", 1, "Graphics object passed to paint()."),
 ("Applet output is shown using:", "System.out only | paint(Graphics g) | main() | console", 1, "Drawn on the applet window."),
 ("HTML tag (old) used to embed an applet:", "<applet> | <java> | <script> | <embed java>", 0, "<applet code=…> (or <object>)."),
 ("Untrusted applets cannot by default:", "Draw graphics | Read/write the local file system | Play sounds | Show text", 1, "Sandbox security."),
 ("Interface implemented to handle button clicks:", "MouseListener | ActionListener | ItemListener | KeyListener", 1, "actionPerformed()."),
 ("Container that can hold components with a title bar and borders:", "Panel | Frame | Canvas | Label", 1, "Frame/JFrame."),
 ("GridLayout arranges components:", "In a single row | In a grid of equal-sized cells | In five regions | One at a time", 1, "Rows × columns."),
 ("Adapter classes are used to:", "Convert types | Avoid implementing all methods of a listener interface | Connect databases | Draw images", 1, "Provide empty implementations."),
])

mcqs("p-servlet", [
 ("GenericServlet is:", "Protocol-dependent | Protocol-independent | HTTP-only | Abstract interface only", 1, "HttpServlet is HTTP-specific."),
 ("Method to send output to the client:", "req.getWriter() | res.getWriter() | out.print() without writer | session.write()", 1, "HttpServletResponse.getWriter()."),
 ("To set the MIME type of the response:", "res.setType() | res.setContentType(\"text/html\") | req.setContentType() | out.setType()", 1, "setContentType."),
 ("Servlet init parameters are read with:", "getInitParameter() from ServletConfig | getParameter() | getAttribute() | getHeader()", 0, "Defined in web.xml <init-param>."),
 ("Data shared across requests in the same request (e.g. during forward) is stored with:", "request.setAttribute() | response.setAttribute() | config.setAttribute() | out.set()", 0, "Request scope."),
 ("Session timeout can be set by:", "session.setMaxInactiveInterval() | res.setTimeout() | req.timeout() | web.html", 0, "Or <session-timeout> in web.xml."),
 ("Which method is called by service() for a form submitted with method=post?", "doGet() | doPost() | doPut() | doForm()", 1, "doPost."),
 ("Servlet filters are used for:", "Database design | Pre/post-processing requests (logging, authentication) | Drawing | Compiling", 1, "Filter chain."),
 ("Cookie values are sent back by the browser in:", "Every request to the same domain/path | Only POST requests | Only first request | Never", 0, "Automatically."),
 ("A servlet’s single instance handling many requests concurrently means instance variables are:", "Thread-safe automatically | Shared and not thread-safe | Copied per request | Read-only", 1, "Use local variables or synchronization."),
 ("WAR file contains:", "A Java desktop app | A packaged web application | Database dump | Native libraries only", 1, "Web Application Archive."),
 ("Folder that contains web.xml:", "META-INF | WEB-INF | lib | classes", 1, "WEB-INF (not directly accessible to clients)."),
])

mcqs("p-jsp", [
 ("Which directive attribute imports Java packages in JSP?", "<%@ page import=\"…\" %> | <%@ include import %> | <%@ taglib import %> | <jsp:import>", 0, "page directive import attribute."),
 ("isThreadSafe=\"false\" in the page directive makes the JSP:", "Faster | Handle one request at a time | Ignore sessions | Error page", 1, "Single-threaded model."),
 ("session=\"false\" in the page directive means:", "No implicit session object | Session expires immediately | Error | Cookies disabled", 0, "session not available."),
 ("errorPage attribute specifies:", "The page to forward to on an uncaught exception | Error logging file | 404 page only | Syntax checker", 0, "Error handling page."),
 ("<jsp:forward page=\"next.jsp\"/> does:", "Client redirect | Server-side forward of the request | Include output | Create bean", 1, "Like RequestDispatcher.forward()."),
 ("<jsp:getProperty name=\"u\" property=\"name\"/> calls:", "u.setName() | u.getName() | u.name | new User()", 1, "Getter."),
 ("JavaBeans must have:", "A public no-argument constructor and getters/setters | A main method | Only static methods | No properties", 0, "Bean conventions; also usually Serializable."),
 ("EL expression ${param.user} reads:", "Session attribute user | Request parameter user | Cookie user | Bean user", 1, "param implicit object."),
 ("Custom tags in JSP are declared with:", "page directive | taglib directive | include directive | jsp:plugin", 1, "<%@ taglib uri prefix %>."),
 ("JSTL core tag for looping:", "<c:if> | <c:forEach> | <c:out> | <c:set>", 1, "<c:forEach>."),
 ("A JSP page is recompiled when:", "Every request | The JSP file is modified | Server restarts only | Never", 1, "Container checks timestamp."),
])

mcqs("p-rmi", [
 ("Package that contains Naming and Remote:", "java.net | java.rmi | javax.rmi.server | java.io", 1, "java.rmi."),
 ("RMI uses which protocol on top of TCP by default?", "HTTP | JRMP | SOAP | FTP", 1, "Java Remote Method Protocol."),
 ("Distributed garbage collection in RMI uses:", "Reference counting with leases | Mark and sweep only | No GC | Manual delete", 0, "Leases (DGC)."),
 ("The ‘skeleton’ is not needed since Java:", "1.1 | 1.2 | 5 | 8", 1, "JDK 1.2 uses reflection on the server side."),
 ("Objects passed as parameters in RMI that are not remote must be:", "Cloneable | Serializable | Runnable | Final", 1, "Passed by value (copied)."),
 ("Remote objects passed as parameters are passed:", "By value | By reference (stub) | Not allowed | As XML", 1, "Stub reference."),
 ("CORBA differs from RMI because CORBA:", "Is Java-only | Is language-independent (uses IDL) | Has no ORB | Uses no network", 1, "Interface Definition Language."),
 ("JDBC URL format begins with:", "http: | jdbc: | odbc: | sql:", 1, "jdbc:subprotocol:subname."),
 ("Method to start a transaction manually in JDBC:", "con.begin() | con.setAutoCommit(false) | con.start() | stmt.begin()", 1, "Then commit()/rollback()."),
 ("Which ResultSet type allows moving backward?", "TYPE_FORWARD_ONLY | TYPE_SCROLL_INSENSITIVE | CONCUR_READ_ONLY | HOLD_CURSORS", 1, "Scrollable."),
 ("DriverManager.getConnection() returns a:", "Statement | Connection | ResultSet | Driver", 1, "Connection object."),
 ("execute() of Statement returns:", "int | boolean (true if a ResultSet is returned) | ResultSet | void", 1, "true for queries."),
 ("InetAddress.getByName(\"host\") returns:", "MAC address | IP address object | Socket | URL", 1, "DNS lookup."),
 ("UDP communication in Java uses:", "Socket and ServerSocket | DatagramSocket and DatagramPacket | URLConnection | RMI", 1, "Datagrams."),
])

mcqs("p-dotnet", [
 ("C# was developed by:", "Sun | Microsoft (Anders Hejlsberg) | Oracle | IBM", 1, "Part of .NET."),
 ("The file extension of a C# source file:", ".java | .cs | .vb | .net", 1, ".cs."),
 ("Value types in .NET are stored on the:", "Heap | Stack (typically) | Disk | Registry", 1, "Reference types on the managed heap."),
 ("Converting a value type to object is called:", "Unboxing | Boxing | Casting | Parsing", 1, "Boxing."),
 ("Which is a reference type in C#?", "int | struct | class | enum", 2, "Classes are reference types."),
 ("A namespace in .NET is used to:", "Run code | Organise classes and avoid name conflicts | Store data | Compile", 1, "Logical grouping."),
 ("ASP.NET code-behind file for page.aspx in C#:", "page.cs | page.aspx.cs | page.code | page.vb", 1, "Separates logic from markup."),
 ("Event that fires when an ASP.NET page loads:", "Page_Init only | Page_Load | Button_Click | Render", 1, "Page_Load."),
 ("IsPostBack property tells whether:", "The page is loaded for the first time or due to a postback | The user is logged in | Cache is full | Session expired", 0, "Avoids re-initialising data."),
 ("Which ADO.NET object fills a DataSet from a database?", "DataReader | DataAdapter | Command | Connection", 1, "Fill() method."),
 ("ExecuteNonQuery() is used for:", "SELECT returning rows | INSERT, UPDATE, DELETE | Reading one value | Opening connection", 1, "Returns rows affected."),
 ("ExecuteScalar() returns:", "Many rows | The first column of the first row | Nothing | A DataSet", 1, "Single value."),
 ("Strong-named assemblies are required for:", "Private deployment | Installing in the GAC | Console apps | Debugging", 1, "Unique identity."),
 ("Visual Studio window showing project files:", "Toolbox | Solution Explorer | Properties | Immediate", 1, "Solution Explorer."),
 ("In Windows Forms, a control’s default event for a Button is:", "Load | Click | TextChanged | Paint", 1, "Click."),
 ("VB.NET and C# can use each other’s classes because of:", "JVM | CLS/CTS and common MSIL | HTML | XML only", 1, "Language interoperability."),
])

mcqs("r-blood", [
 ("A is the father of B. B is the sister of C. D is the mother of A. How is C related to D?", "Grandson/granddaughter | Son | Nephew | Daughter", 0, "C is A’s child, so D’s grandchild (gender of C unknown)."),
 ("P is the brother of Q. R is the father of P. S is the sister of R. How is Q related to S?", "Niece or nephew | Son | Brother | Aunt", 0, "Q is R’s child; S is R’s sister → Q is S’s niece/nephew."),
 ("Pointing to a woman, Rahul said, “She is the daughter of the only child of my grandmother.” How is the woman related to Rahul?", "Sister | Cousin | Mother | Aunt", 0, "Only child of Rahul’s grandmother is his parent; parent’s daughter = sister."),
 ("M is the wife of N. N is the son of O. O is the father of P (a female). How is M related to P?", "Sister | Sister-in-law | Mother | Aunt", 1, "M is the wife of P’s brother."),
 ("A’s mother is B’s sister. How is B related to A?", "Uncle or aunt (maternal) | Father | Brother | Cousin", 0, "B is mother’s sibling."),
 ("If A + B means A is the mother of B and A × B means A is the brother of B, what does P × Q + R mean?", "P is the uncle of R | P is the father of R | P is the brother of R | P is the son of R", 0, "P is Q’s brother; Q is R’s mother → P is R’s maternal uncle."),
 ("Ramesh’s father is the only son of Mohan’s father. How is Mohan related to Ramesh?", "Brother | Father | Grandfather | Uncle", 1, "Only son of Mohan’s father is Mohan himself."),
 ("Meera says, “Ravi’s mother is the only daughter of my mother.” How is Meera related to Ravi?", "Sister | Mother | Aunt | Grandmother", 1, "The only daughter of Meera’s mother is Meera."),
])

mcqs("r-syllogism", [
 ("Statements: All birds are animals. No animal is a plant. Conclusion: No bird is a plant.", "Follows | Does not follow | Probably true | Either", 0, "Birds ⊂ animals, animals ∩ plants = ∅."),
 ("Statements: Some pens are pencils. All pencils are erasers. Conclusion: Some pens are erasers.", "Follows | Does not follow | Cannot say | Either", 0, "Some + All = Some."),
 ("Statements: All rings are bells. Some bells are toys. Conclusion: Some rings are toys.", "Follows | Does not follow | Definitely false | Either", 1, "Toys may lie outside rings."),
 ("Statements: No car is a bus. Some buses are trucks. Conclusion: Some trucks are not cars.", "Follows | Does not follow | Probably false | Either", 0, "The trucks that are buses are not cars."),
 ("Statements: All A are B. All B are C. All C are D. Conclusion: Some D are A.", "Follows | Does not follow | Probably | Either", 0, "All A are D, so some D are A."),
 ("Statements: Some chairs are tables. No table is a desk. Conclusion: No chair is a desk.", "Follows | Does not follow | Definitely true | Either", 1, "Only some chairs (the tables) are known not to be desks."),
])

mcqs("r-direction", [
 ("Facing East, a man turns 135° anticlockwise. Which direction is he facing now?", "North-West | North-East | South-West | South", 0, "East → 90° → North → 45° more → North-West."),
 ("Facing South-West, a girl turns 90° clockwise. She now faces:", "North-West | South-East | North-East | West", 0, "SW + 90° clockwise = NW."),
 ("In the evening, a man’s shadow falls to his left. He is facing:", "North | South | East | West", 1, "Evening sun in the West, shadow East; East on his left means he faces South."),
 ("A starts from home, goes 4 km East, then 3 km North, then 4 km West. Where is he from home?", "3 km North | 3 km South | 4 km East | 7 km North", 0, "East and West cancel."),
 ("If North-East becomes West, what does South become?", "North-East | North-West | East | South-East", 0, "NE → W is a 135° anticlockwise rotation; South → NE."),
])

mcqs("r-arrange", [
 ("A, B, C, D, E sit in a row facing North. C is to the immediate right of A. B is at the extreme left. D is between A and B. E is at the extreme right. Who is in the middle?", "A | C | D | B", 0, "B D A C E."),
 ("Eight people sit around a circular table facing the centre. How many people sit between P and the person opposite P (on one side)?", "2 | 3 | 4 | 1", 1, "Opposite seat is 4 places away; 3 people between on each side."),
 ("In a class, Ravi ranks 12th from the top and 18th from the bottom among students who passed. 5 students failed. Total students:", "34 | 35 | 30 | 29", 0, "Passed = 12 + 18 − 1 = 29; total = 29 + 5 = 34."),
])
