from lib import *

subject("prog", "Programming Concepts (Java, Web, .NET)", 2,
        "Internet basics, Java fundamentals, OOP, exceptions, I/O, applets, servlets, JSP, RMI, JDBC, .NET.")

topic("prog", "p-internet", "Internet & web basics", r"""
## Key ideas
- **Internet**: global network of networks using TCP/IP; began as **ARPANET** (1969).
- **WWW**: invented by **Tim Berners-Lee** (1989, CERN) — HTML + HTTP + URL.
- **URL** anatomy: `https://www.rpsc.rajasthan.gov.in:443/notices/list.jsp?year=2026#top` → scheme, host, port, path, query, fragment.
- **Browser** renders HTML; **web server** (Apache, IIS, Tomcat as servlet container) serves pages.
- Static page vs dynamic page (server-side: Servlet, JSP, ASP.NET, PHP; client-side: JavaScript).

## HTML essentials
`<html><head><title>` … `</head><body>` … structural tags; `<a href>`, `<img src alt>`, `<table><tr><td>`, `<form action method>` with GET (data in URL, bookmarkable, limited) vs POST (data in body, for sensitive/large data).

## Other terms
Intranet (inside an organisation), extranet (shared with partners), ISP, web portal, search engine, cookie (small text stored by browser), cache, proxy server, **XML** (self-describing data, user-defined tags; DTD/XSD validate), **JSON**, AJAX (asynchronous JavaScript + XML).
""")

topic("prog", "p-java", "Java fundamentals", r"""
## Why Java
**Platform independent**: source `.java` → `javac` → **bytecode** `.class` → runs on any **JVM** (“write once, run anywhere”). Created by **James Gosling** at Sun Microsystems (1995; first called *Oak*).

```mermaid
flowchart TB
  S["Hello.java"] -->|javac| B["Hello.class (bytecode)"]
  B --> CL["Class loader"] --> V["Bytecode verifier"] --> I["Interpreter / JIT compiler"] --> OS["Native machine code"]
```
- **JDK** = JRE + development tools (javac, javadoc, jdb). **JRE** = JVM + libraries.
- Features: simple, object-oriented, robust (no pointers, garbage collection), secure (sandbox, verifier), multithreaded, architecture-neutral, portable, distributed, dynamic.

## Program skeleton
```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, RPSC!");
    }
}
```
File name must match the public class: `Hello.java`.

## Primitive data types (8)
| Type | Size | Default |
|---|---|---|
| byte | 8 bit | 0 |
| short | 16 bit | 0 |
| int | 32 bit | 0 |
| long | 64 bit | 0L |
| float | 32 bit | 0.0f |
| double | 64 bit | 0.0d |
| char | **16 bit (Unicode)** | '\u0000' |
| boolean | JVM-dependent | false |

## Operators & control flow
- `>>>` unsigned right shift; `instanceof`; ternary `?:`.
- Integer division truncates: `7/2 = 3`; `7 % 2 = 1`; `5/2.0 = 2.5`.
- **Widening** (int → long) is automatic; **narrowing** needs a cast: `(int) 3.9 = 3`.
- `byte b = 10; b = b + 1;` ✘ compile error (int result); `b += 1;` ✔.
- `if`, `switch` (int, char, String since Java 7, enum), `for`, enhanced `for (int x : arr)`, `while`, `do-while` (runs at least once), `break`, `continue`, labelled break.

## Arrays & strings
```java
int[] a = new int[5];          // all 0
int[][] m = {{1,2},{3,4}};
System.out.println(a.length);  // field, not method
String s = "RPSC";
System.out.println(s.length()); // method
```
- **String is immutable**; literals live in the *string constant pool*.
- `==` compares references; `.equals()` compares content.
- **StringBuffer** — mutable, synchronized (thread-safe). **StringBuilder** — mutable, not synchronized (faster).
- Common methods: `charAt`, `substring(begin, end)` (end excluded), `indexOf`, `toUpperCase`, `trim`, `split`, `compareTo`, `concat`.

## Keywords to remember
`static` (belongs to class), `final` (constant var / no override / no subclass), `this`, `super`, `abstract`, `transient` (skip in serialization), `volatile`, `synchronized`, `native`, `strictfp`. `goto` and `const` are reserved but unused.
""")

topic("prog", "p-oop", "OOP in Java: classes, inheritance, polymorphism", r"""
## Four pillars
| Pillar | In Java |
|---|---|
| **Encapsulation** | private fields + public getters/setters |
| **Inheritance** | `extends` (classes), `implements` (interfaces) |
| **Polymorphism** | overloading (compile time) + overriding (run time) |
| **Abstraction** | abstract classes & interfaces |

## Class skeleton
```java
public class Account {
    private double balance;              // encapsulated
    private static int count = 0;        // shared by all objects

    public Account() { this(0.0); }      // constructor chaining
    public Account(double opening) {
        balance = opening;
        count++;
    }
    public void deposit(double amt) {    // overloaded below
        balance += amt;
    }
    public void deposit(double amt, String note) {
        deposit(amt);
        System.out.println(note);
    }
    public double getBalance() { return balance; }
}
```

## Constructors
- Same name as class, **no return type**, not inherited.
- Default constructor supplied only if you write **none**.
- `this()` / `super()` must be the **first statement**.
- Order: superclass constructor runs first.

## Inheritance types
Single, multilevel, hierarchical ✔. **Multiple inheritance of classes ✘** (diamond problem) — achieved with interfaces.

## Overloading vs overriding
| | Overloading | Overriding |
|---|---|---|
| Where | same class | subclass |
| Signature | must differ (params) | must be same |
| Return type | may differ | same or covariant |
| Binding | compile time (static) | run time (dynamic) |
| static/private/final | can be overloaded | **cannot** be overridden |

```java
class Shape { double area() { return 0; } }
class Circle extends Shape {
    double r = 2;
    @Override double area() { return Math.PI * r * r; }
}
Shape s = new Circle();   // upcasting
s.area();                 // Circle.area() — dynamic method dispatch
```

## Abstract class vs interface
| Abstract class | Interface |
|---|---|
| `abstract class A` | `interface I` |
| can have constructors, state, concrete methods | constants (public static final), abstract methods; default & static methods (Java 8+) |
| single inheritance | a class can implement many |
| any access modifier | methods public by default |

## Access modifiers
| Modifier | Class | Package | Subclass (other pkg) | World |
|---|---|---|---|---|
| private | ✔ | ✘ | ✘ | ✘ |
| default | ✔ | ✔ | ✘ | ✘ |
| protected | ✔ | ✔ | ✔ | ✘ |
| public | ✔ | ✔ | ✔ | ✔ |

## Coupling & cohesion (OO design)
Aim for **low coupling** (classes depend little on each other) and **high cohesion** (a class has one focused responsibility).

## Object class methods
`equals`, `hashCode`, `toString`, `clone`, `finalize`, `getClass`, `wait`, `notify`, `notifyAll`. Every class extends `java.lang.Object`.
""")

topic("prog", "p-exceptions", "Exceptions, packages & multithreading", r"""
## Exception hierarchy
```mermaid
flowchart TB
  T["Throwable"] --> E["Exception"]
  T --> Er["Error (OutOfMemoryError, StackOverflowError)"]
  E --> C["Checked: IOException, SQLException, ClassNotFoundException"]
  E --> R["RuntimeException (unchecked)"]
  R --> R1["ArithmeticException"]
  R --> R2["NullPointerException"]
  R --> R3["ArrayIndexOutOfBoundsException"]
  R --> R4["NumberFormatException"]
```
- **Checked** — compiler forces handling (`try/catch` or `throws`).
- **Unchecked** — RuntimeException and Error.

```java
try {
    int x = 10 / 0;                      // ArithmeticException
} catch (ArithmeticException e) {
    System.out.println("Divide by zero");
} finally {
    System.out.println("always runs");   // skipped only by System.exit()
}
```
- `throw` — throws one exception object. `throws` — declares in the method signature.
- Catch more specific exceptions **before** general ones (else compile error).
- Custom exception: `class MyEx extends Exception { }`.
- try-with-resources (Java 7) auto-closes `AutoCloseable`.

## Packages
`java.lang` (auto-imported), `java.util` (collections), `java.io`, `java.net`, `java.sql`, `java.awt`, `javax.swing`, `java.applet`, `java.rmi`, `javax.servlet`.

## Multithreading
Create a thread by **extending Thread** or **implementing Runnable** (preferred). Call `start()` (new thread), not `run()` (same thread).

```mermaid
stateDiagram-v2
  [*] --> New
  New --> Runnable: start()
  Runnable --> Running: scheduler
  Running --> Runnable: yield()
  Running --> Blocked: sleep() / wait() / I/O
  Blocked --> Runnable: notify() / time up
  Running --> Terminated: run() ends
```
- `synchronized` gives mutual exclusion (monitor lock). `wait()`, `notify()` are in **Object** and must be called inside synchronized code.
- Priorities 1 (MIN) – 10 (MAX), default 5. Daemon threads (e.g. garbage collector) end when all user threads end.

## Collections (quick)
`List` (ArrayList, LinkedList, Vector — synchronized), `Set` (HashSet, TreeSet sorted), `Map` (HashMap allows one null key; Hashtable synchronized, no nulls; TreeMap sorted).
""")

topic("prog", "p-io", "File I/O & serialization", r"""
## Stream families
| Byte streams (8-bit) | Character streams (16-bit) |
|---|---|
| InputStream / OutputStream | Reader / Writer |
| FileInputStream, FileOutputStream | FileReader, FileWriter |
| BufferedInputStream | BufferedReader (`readLine()`) |
| DataInputStream | InputStreamReader (bridge byte→char) |
| ObjectInputStream / ObjectOutputStream | PrintWriter |

`System.in` is an InputStream; `System.out` and `System.err` are PrintStreams.

## Read a text file line by line
```java
import java.io.*;

public class ReadFile {
    public static void main(String[] args) throws IOException {
        try (BufferedReader br = new BufferedReader(new FileReader("data.txt"))) {
            String line;
            while ((line = br.readLine()) != null) {
                System.out.println(line);
            }
        }
    }
}
```

## Serialization
- Class implements **`Serializable`** (marker interface — no methods).
- `ObjectOutputStream.writeObject()` / `ObjectInputStream.readObject()`.
- **`transient`** and **static** fields are not serialized. `serialVersionUID` controls versioning.
- `Externalizable` gives full control (`writeExternal`, `readExternal`).

## Other
`File` class (exists, mkdir, list, delete), `RandomAccessFile` (seek), `Scanner` (java.util) for parsing input.
""")

topic("prog", "p-applet", "Applets, AWT & Swing", r"""
## Applet
A Java program embedded in a web page and run by the browser’s JVM, inside a **sandbox** (no local file access by default). *The Applet API was deprecated in Java 9 and marked for removal in Java 17 — but it is still in the syllabus and asked in exams.*

## Life cycle
```steps
init() — called once when applet is loaded (like a constructor)
start() — called after init and each time the page is revisited
paint(Graphics g) — draws output; triggered by repaint() → update() → paint()
stop() — called when user leaves the page
destroy() — called once when the applet is unloaded
```

## Skeleton
```java
import java.applet.Applet;
import java.awt.Graphics;

/* <applet code="HelloApplet.class" width="300" height="100"></applet> */
public class HelloApplet extends Applet {
    public void init()  { /* set up */ }
    public void paint(Graphics g) {
        g.drawString("Hello RPSC", 50, 50);
    }
}
```
- No `main()` method. Run with **appletviewer** or a browser.
- `<param name="x" value="10">` read with `getParameter("x")`.

## AWT vs Swing
| AWT (java.awt) | Swing (javax.swing) |
|---|---|
| heavyweight (native peers) | lightweight (pure Java) |
| platform look | pluggable look-and-feel |
| Button, Frame, Label | JButton, JFrame, JLabel |

**Layout managers**: FlowLayout (default for Applet & Panel), **BorderLayout** (default for Frame/JFrame content pane — NORTH, SOUTH, EAST, WEST, CENTER), GridLayout, CardLayout, GridBagLayout.

**Event delegation model**: source → event object → listener (ActionListener `actionPerformed`, MouseListener, KeyListener, WindowListener). Adapter classes provide empty implementations.
""")

topic("prog", "p-servlet", "Servlets", r"""
## What & why
A **servlet** is a Java class that runs inside a web container (e.g. Apache **Tomcat**) and handles HTTP requests. Faster than CGI because one instance serves many requests using **threads** (CGI starts a new process per request).

## Life cycle (managed by the container)
```seq
actors: Browser, Web container, Servlet
Browser->Web container: first HTTP request
Web container->Servlet: load class & create instance
Web container->Servlet: init(ServletConfig) — once
Web container->Servlet: service(req, res) → doGet()/doPost()
Servlet->Web container: response (HTML)
Web container->Browser: HTTP response
Browser->Web container: more requests
Web container->Servlet: service() again (new thread each time)
note: On shutdown / undeploy the container calls destroy() once
```

## Skeleton
```java
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

public class LoginServlet extends HttpServlet {
    public void init() throws ServletException { /* one-time setup */ }

    protected void doPost(HttpServletRequest req, HttpServletResponse res)
            throws ServletException, IOException {
        String user = req.getParameter("user");
        res.setContentType("text/html");
        PrintWriter out = res.getWriter();
        out.println("<h2>Welcome " + user + "</h2>");
    }

    public void destroy() { /* release resources */ }
}
```

## Deployment descriptor `web.xml`
```xml
<servlet>
  <servlet-name>login</servlet-name>
  <servlet-class>LoginServlet</servlet-class>
</servlet>
<servlet-mapping>
  <servlet-name>login</servlet-name>
  <url-pattern>/login</url-pattern>
</servlet-mapping>
```
(Or the `@WebServlet("/login")` annotation, Servlet 3.0+.)

## Key interfaces / objects
| Item | Purpose |
|---|---|
| `Servlet` → `GenericServlet` → `HttpServlet` | hierarchy |
| `ServletConfig` | per-servlet init params |
| `ServletContext` | application-wide (one per web app) |
| `RequestDispatcher` | `forward()` (server side) / `include()` |
| `sendRedirect()` | client side redirect (new request, URL changes) |

## Session tracking (HTTP is stateless)
1. **Cookies** (`new Cookie(name, value)`, `res.addCookie`)
2. **URL rewriting** (`encodeURL`)
3. **Hidden form fields**
4. **HttpSession** (`req.getSession()`, `setAttribute`, `invalidate()`)
""")

topic("prog", "p-jsp", "JSP (JavaServer Pages)", r"""
## Idea
HTML with embedded Java; the container **translates JSP → servlet → compiles → runs**. Easier for page designers (presentation) than writing `out.println` everywhere.

## Life cycle
```steps
Translation: page.jsp → page_jsp.java (a servlet)
Compilation: page_jsp.java → page_jsp.class
Loading & instantiation
jspInit() — once
_jspService(request, response) — for every request (you cannot override this)
jspDestroy() — once, at unload
```

## Elements
| Element | Syntax | Goes into |
|---|---|---|
| Directive | `<%@ page import="java.util.*" %>` | translation settings |
| Declaration | `<%! int count = 0; %>` | class body (fields/methods) |
| Scriptlet | `<% count++; %>` | `_jspService()` |
| Expression | `<%= new Date() %>` | `out.print(...)` — **no semicolon** |
| Comment | `<%-- hidden --%>` | not sent to client |
| Action | `<jsp:include>`, `<jsp:forward>`, `<jsp:useBean>`, `<jsp:setProperty>`, `<jsp:getProperty>`, `<jsp:param>` | runtime |

Directives: **page**, **include** (static, at translation time), **taglib** (JSTL / custom tags).

`<%@ include file="x.jsp" %>` = static include at translation time; `<jsp:include page="x.jsp"/>` = dynamic include at request time.

## Implicit objects (9)
`request`, `response`, `out` (JspWriter), `session`, `application` (ServletContext), `config`, `pageContext`, `page` (this), `exception` (only in error pages with `isErrorPage="true"`).

## Skeleton
```jsp
<%@ page contentType="text/html" import="java.util.Date" %>
<html><body>
  <%! int visits = 0; %>
  <% visits++; %>
  <h3>Today is <%= new Date() %></h3>
  <p>Visits: <%= visits %></p>
  <jsp:useBean id="user" class="com.rpsc.User" scope="session"/>
  <jsp:setProperty name="user" property="*"/>
</body></html>
```
Scopes: page < request < session < application. **MVC**: Servlet = controller, JSP = view, JavaBean = model. EL `${user.name}` and **JSTL** (`<c:forEach>`) reduce scriptlets.
""")

topic("prog", "p-rmi", "RMI, JDBC & networking in Java", r"""
## RMI (Remote Method Invocation)
Call methods on an object living in **another JVM**.

```seq
actors: Client, Stub, RMI Registry, Skeleton/Server object
Skeleton/Server object->RMI Registry: Naming.rebind("Calc", obj)
Client->RMI Registry: Naming.lookup("rmi://host/Calc")
RMI Registry->Client: returns stub (proxy)
Client->Stub: add(2, 3)
Stub->Skeleton/Server object: marshalled call over network
Skeleton/Server object->Stub: marshalled result 5
Stub->Client: returns 5
```
- Remote interface **extends `java.rmi.Remote`**; every method **throws `RemoteException`**.
- Server class extends **`UnicastRemoteObject`**.
- Tools: `rmic` (generates stub/skeleton, older), `rmiregistry` (default port **1099**).
- Parameters passed by value need to be **Serializable**. Layers: stub/skeleton → remote reference → transport.

```java
// Remote interface
import java.rmi.*;
public interface Calc extends Remote {
    int add(int a, int b) throws RemoteException;
}
// Server
import java.rmi.server.UnicastRemoteObject;
public class CalcImpl extends UnicastRemoteObject implements Calc {
    public CalcImpl() throws RemoteException { super(); }
    public int add(int a, int b) { return a + b; }
}
// Bind:   Naming.rebind("Calc", new CalcImpl());
// Client: Calc c = (Calc) Naming.lookup("rmi://localhost/Calc");
```

## JDBC steps
```steps
1. Load driver: Class.forName("com.mysql.cj.jdbc.Driver")
2. Connect: Connection con = DriverManager.getConnection(url, user, pwd)
3. Create statement: Statement / PreparedStatement / CallableStatement
4. Execute: executeQuery() → ResultSet; executeUpdate() → int rows
5. Process ResultSet: while (rs.next()) rs.getString("name")
6. Close: rs, stmt, con
```
| Statement type | Use |
|---|---|
| Statement | static SQL |
| **PreparedStatement** | precompiled, `?` parameters, prevents SQL injection |
| CallableStatement | stored procedures `{call proc(?)}` |

Driver types: **Type 1** JDBC-ODBC bridge, **Type 2** native-API, **Type 3** network protocol (middleware), **Type 4** thin / pure Java (most used).

## java.net
`URL`, `URLConnection`, `InetAddress`, **`Socket`** (TCP client), **`ServerSocket`** (TCP server, `accept()`), `DatagramSocket` / `DatagramPacket` (UDP).
""")

topic("prog", "p-dotnet", ".NET framework & visual programming", r"""
## Architecture
```mermaid
flowchart TB
  L["Languages: C#, VB.NET, F#, C++/CLI"] --> CLS["CLS / CTS — common rules & types"]
  CLS --> MSIL["Compiled to MSIL / CIL + metadata (assembly .dll/.exe)"]
  MSIL --> CLR["CLR — JIT compiler, garbage collector, security, exception handling"]
  CLR --> OS["Native code on Windows / OS"]
  FCL["FCL / BCL class libraries: ADO.NET, ASP.NET, Windows Forms, WPF"] --- CLR
```
| Term | Meaning |
|---|---|
| **CLR** | Common Language Runtime — the execution engine (like JVM) |
| **CTS** | Common Type System — data types shared by all .NET languages |
| **CLS** | Common Language Specification — subset rules for interoperability |
| **MSIL / CIL** | intermediate code (like bytecode) |
| **JIT** | converts MSIL to native code at run time |
| **Assembly** | unit of deployment (.dll/.exe) with **manifest**; private or shared (in **GAC**) |
| Managed code | runs under CLR; unmanaged = native |
| **GC** | automatic memory management (generations 0, 1, 2) |

## Visual programming interface (Visual Studio)
- **IDE** with toolbox, **properties window**, solution explorer, form designer, code editor, debugger.
- **Event-driven programming**: controls (Button, TextBox, Label, ComboBox) raise events (Click, Load, TextChanged); you write **event handlers**.
- Windows Forms / WPF (desktop), **ASP.NET** web forms / MVC (web; server controls, ViewState, code-behind `.aspx.cs`), **ADO.NET** (Connection, Command, DataReader — connected; DataSet, DataAdapter — disconnected).

## Java vs .NET mapping
| Java | .NET |
|---|---|
| JVM | CLR |
| Bytecode | MSIL |
| JAR | Assembly |
| JSP / Servlet | ASP.NET |
| JDBC | ADO.NET |
""")

mcqs("p-internet", [
 ("The World Wide Web was invented by:", "Vint Cerf | Tim Berners-Lee | Bill Gates | James Gosling", 1, "At CERN, 1989."),
 ("Predecessor of the Internet:", "NSFNET | ARPANET | ETHERNET | USENET", 1, "ARPANET, 1969."),
 ("Which form method appends data to the URL?", "POST | GET | PUT | DELETE", 1, "GET query string."),
 ("XML is mainly used to:", "Display data | Store and transport data with user-defined tags | Style pages | Compile Java", 1, "Self-describing data."),
 ("A network inside an organisation using Internet technology is:", "Extranet | Intranet | Internet | WAN", 1, "Intranet."),
 ("In a URL, the part after ‘?’ is the:", "Path | Fragment | Query string | Host", 2, "Query parameters."),
 ("Small text data stored by the browser for a website is a:", "Cache | Cookie | Session | Applet", 1, "Cookie."),
 ("AJAX allows:", "Server compilation | Asynchronous updates without full page reload | Database design | Email", 1, "Asynchronous JavaScript and XML."),
 ("Which is a client-side scripting language?", "JSP | Servlet | JavaScript | ASP.NET", 2, "Runs in the browser."),
])

mcqs("p-java", [
 ("Java source code is compiled into:", "Machine code | Bytecode | Assembly | MSIL", 1, ".class bytecode."),
 ("Size of char in Java:", "8 bits | 16 bits | 32 bits | 4 bits", 1, "Unicode, 16 bits."),
 ("Java was originally called:", "Green | Oak | Pine | C++++", 1, "Oak, by James Gosling."),
 ("Which is NOT a primitive type in Java?", "int | boolean | String | char", 2, "String is a class."),
 ("Output of System.out.println(7/2);", "3.5 | 3 | 4 | 3.0", 1, "Integer division."),
 ("Output of System.out.println(10 + 20 + \"Java\");", "1020Java | 30Java | Java30 | Error", 1, "Left to right: 30 then concatenation."),
 ("Output of System.out.println(\"Java\" + 10 + 20);", "Java30 | Java1020 | 30Java | Error", 1, "String first, so both concatenated."),
 ("Which is immutable?", "StringBuffer | StringBuilder | String | char[]", 2, "String."),
 ("Which is thread-safe?", "StringBuilder | StringBuffer | Both | Neither", 1, "StringBuffer is synchronized."),
 ("Length of array arr is obtained by:", "arr.length() | arr.length | arr.size() | length(arr)", 1, "Field, not method."),
 ("“abcdef”.substring(1, 4) returns:", "bcd | bcde | abcd | cde", 0, "Index 1 to 3."),
 ("Default value of a boolean instance variable:", "true | false | null | 0", 1, "false."),
 ("Which keyword prevents a class from being subclassed?", "static | final | abstract | private", 1, "final class."),
 ("JVM is part of:", "JDK only | JRE | javac | javadoc", 1, "JRE = JVM + libraries; JDK includes JRE."),
 ("Which loop executes at least once?", "for | while | do-while | enhanced for", 2, "Condition checked after body."),
 ("`byte b = 10; b = b + 1;` results in:", "11 | Compile-time error | Runtime error | 10", 1, "b + 1 is int; needs cast (b += 1 works)."),
 ("Which operator is the unsigned right shift?", ">> | >>> | << | <<<", 1, ">>> fills with zeros."),
 ("Which is a reserved but unused keyword in Java?", "goto | native | transient | volatile", 0, "goto and const."),
 ("== on two String objects compares:", "Content | References | Length | Hash codes", 1, "Use equals() for content."),
 ("Java’s ‘write once, run anywhere’ is due to:", "Compiler | JVM and bytecode | Pointers | Garbage collector", 1, "Bytecode runs on any JVM."),
])

mcqs("p-oop", [
 ("Method overloading is an example of:", "Run-time polymorphism | Compile-time polymorphism | Encapsulation | Abstraction", 1, "Resolved at compile time."),
 ("Method overriding is resolved at:", "Compile time | Run time | Load time | Link time", 1, "Dynamic method dispatch."),
 ("Java does not support multiple inheritance of classes to avoid:", "Overloading | The diamond problem | Encapsulation | Garbage", 1, "Ambiguity; use interfaces."),
 ("Constructor has:", "void return type | No return type | int return type | Any return type", 1, "No return type."),
 ("Which cannot be overridden?", "public method | protected method | static method | abstract method", 2, "Static methods are hidden, not overridden."),
 ("Call to super() must be:", "Last statement | First statement in constructor | Anywhere | In main", 1, "First statement."),
 ("An interface can contain (Java 8+):", "Constructors | Instance fields | Default and static methods | Private constructors", 2, "Plus abstract methods and constants."),
 ("Variables in an interface are implicitly:", "private | public static final | protected | transient", 1, "Constants."),
 ("Accessible within same package and subclasses in other packages:", "private | default | protected | public", 2, "protected."),
 ("Wrapping data and methods into a single unit is:", "Inheritance | Encapsulation | Polymorphism | Abstraction", 1, "Encapsulation."),
 ("Root class of all classes in Java:", "Main | Object | Class | System", 1, "java.lang.Object."),
 ("Keyword to inherit an interface into a class:", "extends | implements | inherits | uses", 1, "implements."),
 ("Can an abstract class have a constructor?", "No | Yes | Only private | Only if final", 1, "Yes, called via subclass constructors."),
 ("Which keyword refers to the current object?", "super | this | self | me", 1, "this."),
 ("If a class defines a parameterised constructor only, then `new A()`:", "Works | Compile error | Runtime error | Creates null", 1, "No default constructor is generated."),
 ("Good OO design aims for:", "High coupling | Low cohesion | Low coupling and high cohesion | No classes", 2, "Independent, focused classes."),
 ("Upcasting means:", "Subclass reference to superclass type | Superclass to subclass | int to long | Casting to Object only", 0, "Shape s = new Circle();"),
 ("Which method is called by the garbage collector before reclaiming an object (legacy)?", "destroy() | finalize() | delete() | close()", 1, "finalize() — deprecated now."),
])

mcqs("p-exceptions", [
 ("Which is a checked exception?", "ArithmeticException | NullPointerException | IOException | ArrayIndexOutOfBoundsException", 2, "IOException must be handled or declared."),
 ("Superclass of all exceptions and errors:", "Exception | Error | Throwable | RuntimeException", 2, "Throwable."),
 ("finally block is skipped when:", "Exception occurs | return in try | System.exit() is called | catch rethrows", 2, "JVM halts."),
 ("Keyword used to declare exceptions in a method signature:", "throw | throws | try | catch", 1, "throws."),
 ("10 / 0 with ints throws:", "NumberFormatException | ArithmeticException | IOException | No exception", 1, "ArithmeticException."),
 ("Integer.parseInt(\"abc\") throws:", "ArithmeticException | NumberFormatException | ClassCastException | NullPointerException", 1, "NumberFormatException."),
 ("Preferred way to create a thread:", "Extend Thread | Implement Runnable | Extend Object | Use main", 1, "Leaves room to extend another class."),
 ("Calling run() directly instead of start():", "Starts new thread | Runs in current thread | Throws exception | Does nothing", 1, "No new thread."),
 ("wait() and notify() belong to:", "Thread | Runnable | Object | System", 2, "java.lang.Object."),
 ("Default thread priority:", "1 | 5 | 10 | 0", 1, "NORM_PRIORITY = 5."),
 ("Package imported automatically:", "java.util | java.lang | java.io | java.net", 1, "java.lang."),
 ("Which allows one null key?", "Hashtable | HashMap | TreeMap with natural order | None", 1, "HashMap."),
 ("Which collection keeps elements sorted?", "HashSet | TreeSet | ArrayList | LinkedList", 1, "TreeSet."),
 ("Catching Exception before ArithmeticException results in:", "Works fine | Compile-time error (unreachable catch) | Runtime error | Warning only", 1, "More specific must come first."),
 ("synchronized keyword provides:", "Speed | Mutual exclusion | Serialization | Garbage collection", 1, "Monitor lock."),
])

mcqs("p-io", [
 ("Marker interface for serialization:", "Cloneable | Serializable | Runnable | Remote", 1, "No methods."),
 ("Fields not serialized:", "private | transient and static | final | public", 1, "transient (and static)."),
 ("Character streams deal with:", "8-bit bytes | 16-bit Unicode characters | Objects | Bits", 1, "Reader/Writer."),
 ("Method to read a whole line:", "read() | readLine() of BufferedReader | next() of File | getLine()", 1, "BufferedReader.readLine()."),
 ("Bridge from byte stream to character stream:", "BufferedReader | InputStreamReader | FileReader | PrintStream", 1, "InputStreamReader."),
 ("System.out is an object of:", "PrintWriter | PrintStream | OutputStream only | Writer", 1, "PrintStream."),
 ("Class that allows reading/writing at any position in a file:", "FileReader | RandomAccessFile | Scanner | File", 1, "seek()."),
 ("ObjectOutputStream method to serialize:", "writeObject() | serialize() | saveObject() | write()", 0, "writeObject()."),
])

mcqs("p-applet", [
 ("Which applet method is called only once at load time?", "start() | init() | paint() | stop()", 1, "init()."),
 ("Applet life cycle order:", "start, init, paint, destroy, stop | init, start, paint, stop, destroy | init, paint, start, destroy | paint, init, start, stop", 1, "init → start → paint → stop → destroy."),
 ("repaint() calls:", "paint() directly | update() which calls paint() | init() | start()", 1, "repaint → update → paint."),
 ("Applets do NOT have:", "init() | paint() | main() | destroy()", 2, "Browser/appletviewer drives them."),
 ("Default layout of a Frame/JFrame content pane:", "FlowLayout | BorderLayout | GridLayout | CardLayout", 1, "BorderLayout."),
 ("Default layout of Applet and Panel:", "FlowLayout | BorderLayout | GridLayout | None", 0, "FlowLayout."),
 ("Swing components are:", "Heavyweight | Lightweight | Native | Platform-dependent", 1, "Pure Java."),
 ("Method in ActionListener:", "actionPerformed() | itemStateChanged() | mouseClicked() | keyPressed()", 0, "actionPerformed(ActionEvent e)."),
 ("Applet parameters are read using:", "getParam() | getParameter() | readParam() | param()", 1, "getParameter(\"name\")."),
 ("Tool to test applets without a browser:", "javac | appletviewer | jdb | javap", 1, "appletviewer."),
 ("Java event-handling model is called:", "Inheritance model | Delegation event model | Polling model | Hierarchical model", 1, "Delegation."),
])

mcqs("p-servlet", [
 ("Servlet life-cycle method called once at initialisation:", "service() | init() | doGet() | destroy()", 1, "init()."),
 ("Method called for every request:", "init() | service() | destroy() | main()", 1, "service() dispatches to doGet/doPost."),
 ("Servlets are better than CGI mainly because they:", "Use processes per request | Use threads, one instance | Run in browser | Need no server", 1, "Lower overhead."),
 ("Object shared by the whole web application:", "ServletConfig | ServletContext | HttpSession | Request", 1, "One per web app."),
 ("sendRedirect() differs from forward() because it:", "Is server side | Makes the browser send a new request | Keeps request attributes | Is faster", 1, "Client-side redirect."),
 ("Deployment descriptor file:", "server.xml | web.xml | index.xml | context.jsp", 1, "WEB-INF/web.xml."),
 ("Which is NOT a session tracking technique?", "Cookies | URL rewriting | Hidden fields | Applet parameters", 3, "Others are standard."),
 ("To obtain a session object:", "req.getSession() | res.getSession() | new Session() | getServletContext()", 0, "HttpServletRequest.getSession()."),
 ("Package containing HttpServlet:", "javax.servlet | javax.servlet.http | java.net | java.http", 1, "javax.servlet.http (jakarta in newer versions)."),
 ("Popular servlet container:", "Apache Tomcat | MySQL | Eclipse | Oracle DB", 0, "Tomcat."),
 ("To read a form field value:", "req.getAttribute() | req.getParameter() | res.getParameter() | session.getValue()", 1, "getParameter(\"name\")."),
 ("destroy() is called:", "On every request | Once before unloading | Never | After init", 1, "Once."),
])

mcqs("p-jsp", [
 ("JSP is translated into a:", "Applet | Servlet | Bean | Class library", 1, "Then compiled."),
 ("Syntax of a JSP expression:", "<% %> | <%= %> | <%! %> | <%@ %>", 1, "No semicolon inside."),
 ("Declarations in JSP use:", "<%= %> | <%! %> | <% %> | <%-- --%>", 1, "Class-level members."),
 ("Number of JSP implicit objects:", "7 | 8 | 9 | 10", 2, "request, response, out, session, application, config, pageContext, page, exception."),
 ("Implicit object available only in error pages:", "page | exception | config | out", 1, "isErrorPage=\"true\"."),
 ("‘out’ in JSP is of type:", "PrintWriter | JspWriter | PrintStream | Writer", 1, "JspWriter."),
 ("Static include at translation time:", "<jsp:include> | <%@ include file %> | <jsp:forward> | <c:import>", 1, "Include directive."),
 ("Method you cannot override in JSP:", "jspInit() | jspDestroy() | _jspService() | None", 2, "Generated by the container."),
 ("Action to use a JavaBean:", "<jsp:bean> | <jsp:useBean> | <jsp:getBean> | <jsp:object>", 1, "useBean."),
 ("‘application’ implicit object is of type:", "HttpSession | ServletContext | ServletConfig | PageContext", 1, "ServletContext."),
 ("In MVC with JSP & servlets, the view is usually:", "Servlet | JSP | JavaBean | Database", 1, "JSP renders; servlet controls."),
 ("Widest JSP scope:", "page | request | session | application", 3, "application."),
 ("JSP comment not sent to client:", "<!-- --> | <%-- --%> | // | /* */ in HTML", 1, "JSP comment."),
])

mcqs("p-rmi", [
 ("A remote interface must extend:", "Serializable | java.rmi.Remote | UnicastRemoteObject | Runnable", 1, "Remote."),
 ("Every remote method must throw:", "IOException | RemoteException | SQLException | NamingException", 1, "RemoteException."),
 ("Default port of rmiregistry:", "1099 | 8080 | 1521 | 3306", 0, "1099."),
 ("Client-side proxy in RMI:", "Skeleton | Stub | Registry | Marshaller", 1, "Stub."),
 ("Server object in RMI typically extends:", "Remote | UnicastRemoteObject | RemoteException | Naming", 1, "UnicastRemoteObject."),
 ("Method used by the client to get a remote reference:", "Naming.bind() | Naming.lookup() | Naming.rebind() | getRemote()", 1, "lookup()."),
 ("JDBC driver that is pure Java and talks directly to the DB:", "Type 1 | Type 2 | Type 3 | Type 4", 3, "Thin driver."),
 ("JDBC-ODBC bridge driver is:", "Type 1 | Type 2 | Type 3 | Type 4", 0, "Type 1."),
 ("Best statement for parameterised, precompiled queries:", "Statement | PreparedStatement | CallableStatement | ResultSet", 1, "Also prevents SQL injection."),
 ("Used to call stored procedures:", "Statement | PreparedStatement | CallableStatement | Connection", 2, "CallableStatement."),
 ("executeUpdate() returns:", "ResultSet | int (rows affected) | boolean | void", 1, "Row count."),
 ("ResultSet cursor initially points:", "At first row | Before the first row | At last row | After last row", 1, "Call next() first."),
 ("Class for a TCP server socket:", "Socket | ServerSocket | DatagramSocket | URLConnection", 1, "ServerSocket.accept()."),
 ("Converting parameters to a network format in RMI is called:", "Serialization only | Marshalling | Binding | Lookup", 1, "Marshalling / unmarshalling."),
])

mcqs("p-dotnet", [
 ("Execution engine of .NET:", "JVM | CLR | CLS | FCL", 1, "Common Language Runtime."),
 (".NET code is compiled first to:", "Bytecode | MSIL/CIL | Machine code | Assembly language", 1, "Intermediate language."),
 ("Ensures data types are common across .NET languages:", "CLS | CTS | CLR | JIT", 1, "Common Type System."),
 ("Shared assemblies are stored in the:", "Registry | GAC | bin folder | System32", 1, "Global Assembly Cache."),
 ("Metadata describing an assembly is the:", "Manifest | Header | Namespace | Stub", 0, "Assembly manifest."),
 ("Code executed under the control of CLR is:", "Unmanaged | Managed | Native | Interpreted", 1, "Managed code."),
 ("Disconnected data access in ADO.NET uses:", "DataReader | DataSet | Command | Connection only", 1, "DataSet + DataAdapter."),
 ("Visual programming in .NET is:", "Procedural only | Event-driven | Batch | Command line", 1, "Controls raise events handled by code."),
 ("Window to change a control’s attributes at design time in Visual Studio:", "Toolbox | Properties window | Solution Explorer | Output", 1, "Properties window."),
 ("ASP.NET stores page state across postbacks in:", "Cookies only | ViewState | Session only | Cache", 1, "ViewState hidden field."),
 ("JIT compiler converts:", "Source to MSIL | MSIL to native code | Native to MSIL | C# to VB", 1, "At run time."),
 ("Subset of rules every .NET language must follow for interoperability:", "CTS | CLS | CLR | BCL", 1, "Common Language Specification."),
])

ff("Programming", """
JVM = Java Virtual Machine
JRE = Java Runtime Environment
JDK = Java Development Kit
JIT = Just-In-Time (compiler)
API = Application Programming Interface
OOP = Object-Oriented Programming
AWT = Abstract Window Toolkit
JFC = Java Foundation Classes
JSP = JavaServer Pages
JSTL = JSP Standard Tag Library
EL = Expression Language
J2EE / Java EE = Java 2 Platform, Enterprise Edition
EJB = Enterprise JavaBeans
RMI = Remote Method Invocation
JNDI = Java Naming and Directory Interface
JDBC = Java Database Connectivity
ODBC = Open Database Connectivity
CGI = Common Gateway Interface
MVC = Model View Controller
GUI = Graphical User Interface
IDE = Integrated Development Environment
JAR = Java Archive
WAR = Web Application Archive
CORBA = Common Object Request Broker Architecture
IDL = Interface Definition Language
HTML = HyperText Markup Language
XML = eXtensible Markup Language
DTD = Document Type Definition
XSD = XML Schema Definition
JSON = JavaScript Object Notation
AJAX = Asynchronous JavaScript and XML
DOM = Document Object Model
CSS = Cascading Style Sheets
WWW = World Wide Web
W3C = World Wide Web Consortium
ARPANET = Advanced Research Projects Agency Network
ISP = Internet Service Provider
CLR = Common Language Runtime
CTS = Common Type System
CLS = Common Language Specification
MSIL = Microsoft Intermediate Language
CIL = Common Intermediate Language
FCL = Framework Class Library
BCL = Base Class Library
GAC = Global Assembly Cache
ADO = ActiveX Data Objects
ASP = Active Server Pages
WPF = Windows Presentation Foundation
GC = Garbage Collector
""")
