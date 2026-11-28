# Python + FastAPI + PostgreSQL --- Learning Reference

A consolidated reference for the Employee CRUD application built with
Python, FastAPI, SQLAlchemy, and PostgreSQL.

## 1. Python Basics --- From Java to Python

This section covers foundational Python concepts useful for
understanding the FastAPI application. Java comparisons are included to
make the transition easier.

### 1.1 Python vs Java --- Key Differences

  -------------------------------------------------------------------------------------------------
  Topic                   Python                         Java
  ----------------------- ------------------------------ ------------------------------------------
  Typing                  Dynamically typed; type hints  Statically typed
                          are optional                   

  Variable declaration    Assign a value directly        Declare a type, then assign

  Statement terminator    No semicolon required          Semicolon normally required

  Code blocks             Indentation defines blocks     Braces `{}` define blocks

  Compilation/execution   Commonly run by the Python     Compiled to JVM bytecode and run on the
                          interpreter; bytecode may be   JVM
                          generated internally           

  Object orientation      Supports classes and objects,  Class-based object-oriented language
                          as well as procedural and      
                          functional styles              

  Null value              `None`                         `null`

  Package management      `pip`, virtual environments,   Maven or Gradle
                          `requirements.txt`             

  Entry point             Commonly a module or script;   `public static void main(String[] args)`
                          optional                       
                          `if __name__ == "__main__":`   
  -------------------------------------------------------------------------------------------------

Example:

**Java**

``` java
String name = "Ravi";
int age = 30;
```

**Python**

``` python
name = "Ravi"
age = 30
```

Python determines the runtime type from the assigned value. Type hints
can document expected types and help static analysis, but Python does
not enforce them automatically at runtime.

### 1.2 Variables and Assignment

A variable is a name that refers to an object/value.

``` python
name = "Ravi"
age = 30
salary = 65000.50
is_active = True
```

Java comparison:

``` java
String name = "Ravi";
int age = 30;
double salary = 65000.50;
boolean isActive = true;
```

Python uses `=` for assignment. You do not declare a variable's type
first.

### 1.3 Built-in Data Types

  ---------------------------------------------------------------------------
  Python type       Example               Description       Java comparison
  ----------------- --------------------- ----------------- -----------------
  `int`             `age = 30`            Whole number      `int`, `long`

  `float`           `salary = 65000.50`   Floating-point    `float`, `double`
                                          number            

  `str`             `name = "Ravi"`       Text/string       `String`

  `bool`            `is_active = True`    Boolean value     `boolean`
                                          (`True` or        
                                          `False`)          

  `NoneType`        `result = None`       Absence of a      `null` reference
                                          value             concept

  `list`            `[10, 20, 30]`        Ordered, mutable  `ArrayList`
                                          collection        

  `tuple`           `(10, 20, 30)`        Ordered,          No exact direct
                                          immutable         equivalent;
                                          collection        immutable
                                                            record-like
                                                            grouping

  `set`             `{10, 20, 30}`        Collection of     `HashSet`
                                          unique values     

  `dict`            `{"name": "Ravi"}`    Key-value mapping `HashMap`
  ---------------------------------------------------------------------------

Check a value's type with `type()`:

``` python
name = "Ravi"
age = 30
salary = 65000.50

print(type(name))    # <class 'str'>
print(type(age))     # <class 'int'>
print(type(salary))  # <class 'float'>
```

**Important:** Python's `bool` values are `True` and `False`, with
capital first letters. Python's `None` is also capitalized.

### 1.4 Type Conversion (Casting)

Convert a value from one type to another using functions such as
`int()`, `float()`, `str()` and `bool()`.

``` python
age_text = "30"
age = int(age_text)

salary_text = "65000.50"
salary = float(salary_text)

employee_id = 101
employee_id_text = str(employee_id)
```

Java comparison: explicit conversions such as `Integer.parseInt("30")`
or `String.valueOf(101)`.

Invalid conversions can raise `ValueError`:

``` python
age = int("thirty")  # ValueError
```

### 1.5 Operators

  -----------------------------------------------------------------------
  Operator category       Python examples         Purpose
  ----------------------- ----------------------- -----------------------
  Arithmetic              `+`, `-`, `*`, `/`,     Mathematical operations
                          `//`, `%`, `**`         

  Comparison              `==`, `!=`, `>`, `<`,   Compare values
                          `>=`, `<=`              

  Assignment              `=`, `+=`, `-=`, `*=`   Assign/update values

  Logical                 `and`, `or`, `not`      Combine conditions

  Membership              `in`, `not in`          Check membership in a
                                                  collection

  Identity                `is`, `is not`          Check whether two
                                                  references point to the
                                                  same object
  -----------------------------------------------------------------------

Examples:

``` python
a = 10
b = 3

print(a + b)   # 13
print(a / b)   # 3.333...
print(a // b)  # 3: floor division
print(a % b)   # 1: remainder
print(a ** b)  # 1000: exponentiation

print(a > b and b > 0)  # True
print("IT" in ["IT", "HR"])  # True
```

Java comparison: `&&` is Python's `and`; `||` is `or`; `!` is `not`.
Python uses `==` for value equality and `is` for object identity. Use
`is None` when checking for `None`.

### 1.6 Conditional Statements

Python uses `if`, `elif` and `else`. Indentation defines each block.

``` python
salary = 65000

if salary >= 50000:
    print("Eligible")
elif salary >= 30000:
    print("Review")
else:
    print("Not eligible")
```

Java comparison:

``` java
if (salary >= 50000) {
    System.out.println("Eligible");
} else if (salary >= 30000) {
    System.out.println("Review");
} else {
    System.out.println("Not eligible");
}
```

Python has no braces around the blocks. Consistent indentation is
mandatory.

### 1.7 Loops

**For loop** --- iterates over items in a sequence:

``` python
departments = ["IT", "HR", "Finance"]

for department in departments:
    print(department)
```

**While loop** --- repeats while a condition is true:

``` python
count = 1

while count <= 3:
    print(count)
    count += 1
```

Java comparison: enhanced `for` loop and `while` loop.

Useful loop keywords:

  -----------------------------------------------------------------------
  Keyword                 Meaning                 Java comparison
  ----------------------- ----------------------- -----------------------
  `break`                 Exits the loop          `break`

  `continue`              Skips to the next       `continue`
                          iteration               

  `range()`               Produces a sequence of  Often used with a
                          numbers                 counter loop
  -----------------------------------------------------------------------

Example:

``` python
for number in range(1, 4):
    print(number)  # 1, 2, 3
```

The ending value in `range(1, 4)` is excluded.

### 1.8 Collections: List, Tuple, Set and Dictionary

**List** --- ordered and mutable:

``` python
employees = ["Ravi", "Priya", "Kumar"]
employees.append("Anu")
print(employees[0])
```

Java comparison: `ArrayList<String>`.

**Tuple** --- ordered and immutable:

``` python
coordinates = (10, 20)
print(coordinates[0])
```

A tuple cannot have its elements reassigned after creation.

**Set** --- stores unique values:

``` python
departments = {"IT", "HR", "IT"}
print(departments)  # Contains only unique values
```

Java comparison: `HashSet<String>`.

**Dictionary** --- stores key-value pairs:

``` python
employee = {
    "id": 101,
    "name": "Ravi",
    "department": "IT"
}

print(employee["name"])
print(employee.get("email"))  # None if key is absent
```

Java comparison: `Map<String, Object>` / `HashMap`.

### 1.9 Functions

A function is a reusable block of code. Define it using `def`; use
`return` to send a result back.

``` python
def calculate_bonus(salary: float, percentage: float) -> float:
    return salary * percentage / 100


bonus = calculate_bonus(65000, 10)
print(bonus)
```

Java comparison:

``` java
double calculateBonus(double salary, double percentage) {
    return salary * percentage / 100;
}
```

Important terms:

  -----------------------------------------------------------------------
  Term                    Meaning                 Java comparison
  ----------------------- ----------------------- -----------------------
  `def`                   Defines a function      Method declaration

  Parameter               Variable declared in    Method parameter
                          function definition     

  Argument                Value passed when       Method argument
                          calling a function      

  `return`                Sends a result back to  `return`
                          caller                  

  Default argument        Parameter with a        Overload/defaulting
                          default value           pattern; no exact Java
                                                  syntax equivalent
  -----------------------------------------------------------------------

Example with a default argument:

``` python
def greet(name: str = "Employee") -> str:
    return f"Hello, {name}"
```

### 1.10 String Handling and f-Strings

Strings are text values. Python supports single quotes, double quotes
and triple-quoted strings.

``` python
first_name = "Ravi"
department = "IT"

message = f"Employee {first_name} works in {department}"
print(message)
```

An f-string is a convenient way to embed expressions inside a string. It
is similar in purpose to Java string formatting or text blocks with
concatenation/interpolation.

Useful string operations:

``` python
name = "  ravi kumar  "

print(name.strip())       # Remove surrounding whitespace
print(name.upper())       # Uppercase
print(name.lower())       # Lowercase
print(name.replace("ravi", "Ravi"))
print(name.split())       # Split into a list of words
```

### 1.11 Classes and Objects

A class defines a structure and behavior; an object is an instance of a
class.

``` python
class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)


employee = Employee("Ravi", 65000)
employee.display()
```

Java comparison:

``` java
class Employee {
    String name;
    double salary;

    Employee(String name, double salary) {
        this.name = name;
        this.salary = salary;
    }

    void display() {
        System.out.println(name + " " + salary);
    }
}
```

Important Python class terms:

  -----------------------------------------------------------------------
  Term                    Meaning                 Java comparison
  ----------------------- ----------------------- -----------------------
  `class`                 Defines a class         `class`

  `__init__()`            Initializer called when Constructor-like
                          an instance is created  initialization

  `self`                  Reference to the        `this`
                          current instance;       
                          explicitly written in   
                          instance methods        

  Attribute               Data associated with an Instance field
                          object                  

  Method                  Function defined in a   Method
                          class                   

  `__init__`              Special/dunder method   Constructor-related
                                                  lifecycle syntax; not
                                                  exactly the same as
                                                  Java constructor
  -----------------------------------------------------------------------

### 1.12 Indentation and Code Blocks

Python uses indentation to define blocks instead of curly braces.

``` python
if is_active:
    print("Active")
    print("Employee can access the system")

print("This line is outside the if block")
```

The two indented statements belong to the `if` block. The last statement
does not.

Use consistent indentation, normally four spaces per level. Incorrect
indentation can cause `IndentationError`.

### 1.13 Exception Handling

Use `try`, `except`, `else` and `finally` to handle errors.

``` python
try:
    age = int("30")
except ValueError:
    print("Invalid age")
else:
    print("Conversion successful")
finally:
    print("Conversion attempt completed")
```

Java comparison: `try`, `catch`, `else` has no direct Java equivalent,
and `finally`.

Common Python exceptions:

  -----------------------------------------------------------------------------
  Exception               Typical cause           Java comparison
  ----------------------- ----------------------- -----------------------------
  `ValueError`            Correct type but        `IllegalArgumentException`
                          invalid value for an    concept
                          operation               

  `TypeError`             Operation used with an  Type-related runtime error
                          inappropriate type      

  `KeyError`              Dictionary key does not Missing map key access
                          exist                   

  `IndexError`            Sequence index is out   `IndexOutOfBoundsException`
                          of range                

  `FileNotFoundError`     File does not exist     `FileNotFoundException`

  `ImportError`           Import could not be     Class/module loading issue
                          completed               
  -----------------------------------------------------------------------------

### 1.14 `None`, Truthiness and Optional Values

`None` represents the absence of a value. Check it using `is None` or
`is not None`.

``` python
employee = None

if employee is None:
    print("Employee not found")
```

Java comparison: `employee == null`.

Python also treats some values as false in conditions, including
`False`, `None`, `0`, `0.0`, `""`, `[]`, `{}` and `set()`.

``` python
employees = []

if not employees:
    print("No employees found")
```

For clarity, use explicit `is None` checks when testing whether a value
is specifically `None`.

### 1.15 Mutable and Immutable Objects

  -----------------------------------------------------------------------
  Category                Examples                Meaning
  ----------------------- ----------------------- -----------------------
  Common mutable types    `list`, `dict`, `set`   Contents can be changed

  Common immutable types  `int`, `float`, `bool`, Value/object contents
                          `str`, `tuple`          cannot be changed in
                                                  place
  -----------------------------------------------------------------------

Example:

``` python
departments = ["IT", "HR"]
departments.append("Finance")  # Mutates the list

name = "Ravi"
name = name + " Kumar"          # Creates a new string value and rebinds name
```

This distinction matters when passing collections between functions
because multiple variables can refer to the same mutable object.

### 1.16 Useful Built-in Functions

  ------------------------------------------------------------------------
  Function                Purpose                 Example
  ----------------------- ----------------------- ------------------------
  `print()`               Displays output         `print(name)`

  `type()`                Returns an object's     `type(age)`
                          type                    

  `len()`                 Returns length/number   `len(employees)`
                          of items                

  `range()`               Generates a number      `range(1, 5)`
                          sequence                

  `str()`                 Converts to string      `str(100)`

  `int()`                 Converts to integer     `int("100")`

  `float()`               Converts to float       `float("10.5")`

  `list()`                Creates/converts to     `list((1, 2))`
                          list                    

  `dict()`                Creates/converts to     `dict(name="Ravi")`
                          dictionary              

  `isinstance()`          Checks whether an       `isinstance(age, int)`
                          object is an instance   
                          of a type               

  `enumerate()`           Iterates with index and `enumerate(employees)`
                          value                   

  `zip()`                 Iterates over multiple  `zip(names, salaries)`
                          iterables together      
  ------------------------------------------------------------------------

### 1.17 Main Module Entry Point

A Python module can check whether it is being run directly:

``` python
if __name__ == "__main__":
    print("This file is running directly")
```

`__name__` is set to `"__main__"` when the file is run as the main
program. When imported as a module, it has the module's name.

Java comparison: the application entry point is conventionally
`public static void main(String[] args)`. Python does not require this
exact pattern, and FastAPI applications are commonly started by an ASGI
server such as Uvicorn.

## 5. Python Fundamentals --- Quick Revision

  Concept              Python syntax            Java comparison
  -------------------- ------------------------ ----------------------------
  String               `name = "Ravi"`          `String name = "Ravi";`
  Integer              `age = 30`               `int age = 30;`
  Float                `salary = 65000.5`       `double salary = 65000.5;`
  Boolean              `active = True`          `boolean active = true;`
  Null/absence         `value = None`           `value = null;`
  List                 `items = [1, 2, 3]`      `List<Integer>`
  Tuple                `items = (1, 2, 3)`      No exact direct equivalent
  Set                  `items = {1, 2, 3}`      `Set<Integer>`
  Dictionary           `employee = {"id": 1}`   `Map<String, Integer>`
  Function             `def get_data():`        Method
  Class                `class Employee:`        `class Employee`
  Current instance     `self`                   `this`
  Condition            `if value > 10:`         `if (value > 10) {}`
  Logical AND          `and`                    `&&`
  Logical OR           `or`                     `||`
  Logical NOT          `not`                    `!`
  No-value check       `value is None`          `value == null`
  Exception handling   `try` / `except`         `try` / `catch`
  Loop                 `for item in items:`     Enhanced `for` loop

------------------------------------------------------------------------

## 1. Project Overview

The application implements five REST API operations:

  ----------------------------------------------------------------------------
  Operation       HTTP method     Endpoint                     Success status
  --------------- --------------- ---------------------------- ---------------
  Create employee POST            `/employees/`                201 Created

  Retrieve all    GET             `/employees/`                200 OK
  employees                                                    

  Retrieve        GET             `/employees/{employee_id}`   200 OK
  employee by ID                                               

  Update employee PUT             `/employees/{employee_id}`   200 OK

  Delete employee DELETE          `/employees/{employee_id}`   204 No Content
  ----------------------------------------------------------------------------

All five operations were manually tested through FastAPI Swagger UI. The
application uses a local PostgreSQL database named `employee_db` and a
table named `emp`.

## 2. Technology Stack

  ----------------------------------------------------------------------
  Technology             Purpose                Java comparison
  ---------------------- ---------------------- ------------------------
  Python 3.12            Programming language   Java

  FastAPI                REST API framework     Spring Boot

  Uvicorn                ASGI application       Embedded server concept
                         server                 

  SQLAlchemy             ORM and database       Hibernate/JPA
                         interaction            

  PostgreSQL 16          Relational database    PostgreSQL

  Psycopg 3              PostgreSQL driver      JDBC driver

  Pydantic               Data validation and    DTO validation / Bean
                         serialization          Validation

  Pydantic Settings      Application            Externalized Spring
                         configuration          configuration

  Pytest                 Python testing         JUnit
                         framework (planned)    

  HTTPX                  HTTP client and test   RestTemplate/WebClient
                         requests (planned)     use cases
  ----------------------------------------------------------------------

## 3. Project Structure

``` text
fastapi-employee-crud/
├── app/
│   ├── api/
│   │   └── employee.py
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   └── dependencies.py
│   ├── models/
│   │   └── employee.py
│   ├── repositories/
│   │   └── employee_repository.py
│   ├── schemas/
│   │   └── employee.py
│   ├── services/
│   │   └── employee_service.py
│   └── main.py
├── tests/
├── .env
├── .gitignore
├── requirements.txt
├── create_tables.py
└── README.md
```

### Layer responsibilities

  -----------------------------------------------------------------------
  Layer                   Responsibility          Spring Boot comparison
  ----------------------- ----------------------- -----------------------
  API                     Receives HTTP requests  `@RestController`
                          and returns responses   

  Service                 Contains business logic `@Service`
                          and coordinates         
                          operations              

  Repository              Performs database       `@Repository` / Spring
                          operations              Data repository

  Model                   Maps Python classes to  JPA `@Entity`
                          database tables         

  Schema                  Defines and validates   DTOs with Bean
                          API request/response    Validation
                          data                    

  Core                    Holds configuration,    Configuration and bean
                          database setup and      setup
                          dependencies            
  -----------------------------------------------------------------------

### Application flow

``` text
Client
  |
  v
FastAPI API / Controller
  |
  v
Service Layer
  |
  v
Repository Layer
  |
  v
SQLAlchemy ORM
  |
  v
PostgreSQL Database
```

## 4. Python Fundamentals

  -----------------------------------------------------------------------
  Terminology             Meaning                 Java comparison
  ----------------------- ----------------------- -----------------------
  Module                  Python file containing  Source file
                          code, functions or      
                          classes                 

  Package                 Directory grouping      Java package
                          Python modules,         
                          commonly containing     
                          `__init__.py`           

  Import                  Makes code from another `import`
                          module available        

  Type hint               Indicates expected      Static type
                          types for parameters    declaration; Python
                          and return values       does not enforce hints
                                                  in the same way at
                                                  runtime

  `None`                  Represents no value     `null`

  `list[Employee]`        List containing         `List<Employee>`
                          Employee objects        

  `str \| None`           String or `None`        Nullable `String`

  Virtual environment     Isolates project        Separate project
                          dependencies            dependency environment

  `pip`                   Installs Python         Maven/Gradle dependency
                          packages                resolution

  `requirements.txt`      Lists Python            Dependency list in
                          dependencies            `pom.xml` / Gradle
  -----------------------------------------------------------------------

Example:

``` python
def get_employee_by_id(employee_id: int) -> Employee | None:
    return db.get(Employee, employee_id)
```

The type hints communicate that `employee_id` is an integer and the
function returns either an `Employee` or `None`.

## 5. FastAPI Terminology

  -----------------------------------------------------------------------
  Terminology           Meaning               Spring Boot comparison
  --------------------- --------------------- ---------------------------
  FastAPI               Framework for         Spring Boot
                        building APIs         

  `APIRouter`           Groups related API    Controller /
                        routes                `@RequestMapping` grouping

  `@router.post()`      Declares a POST       `@PostMapping`
                        endpoint              

  `@router.get()`       Declares a GET        `@GetMapping`
                        endpoint              

  `@router.put()`       Declares a PUT        `@PutMapping`
                        endpoint              

  `@router.delete()`    Declares a DELETE     `@DeleteMapping`
                        endpoint              

  `Depends()`           Declares a dependency Dependency injection
                        to be provided by     
                        FastAPI               

  `HTTPException`       Raises an HTTP error  `ResponseStatusException`
                        response              

  `response_model`      Defines and validates Response DTO
                        response structure    

  Uvicorn               Runs the ASGI         Embedded server concept
                        application           

  Swagger UI            Interactive API       Springdoc OpenAPI UI
                        documentation and     
                        testing               
  -----------------------------------------------------------------------

Example:

``` python
@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_employee(
    employee_data: EmployeeCreate,
    db: Session = Depends(get_db)
):
    return employee_service.create_employee(db, employee_data)
```

This defines a POST route, validates the request using `EmployeeCreate`,
obtains a database session through dependency injection, and shapes the
response using `EmployeeResponse`.

## 6. Pydantic Terminology

Pydantic validates input data and helps serialize output data.

  ----------------------------------------------------------------------
  Terminology              Meaning                Java comparison
  ------------------------ ---------------------- ----------------------
  `BaseModel`              Base class for         DTO class
                           Pydantic models        

  `Field()`                Declares field         Bean Validation
                           constraints and        annotations
                           defaults               

  `EmailStr`               Validates email format `@Email`

  `min_length`             Minimum string length  `@Size(min = ...)`

  `max_length`             Maximum string length  `@Size(max = ...)`

  `ge`                     Greater than or equal  Minimum-value
                           to                     constraint

  `ConfigDict`             Configures Pydantic    Model configuration
                           model behavior         

  `from_attributes=True`   Allows reading values  Reading data from ORM
                           from object attributes entity

  `model_dump()`           Converts a model into  DTO-to-map conversion
                           a Python dictionary    
  ----------------------------------------------------------------------

### Employee schemas

  Schema               Purpose
  -------------------- -------------------------------------------
  `EmployeeCreate`     Validates incoming employee creation data
  `EmployeeUpdate`     Validates incoming employee update data
  `EmployeeResponse`   Defines employee data returned by the API

Example:

``` python
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EmployeeCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    department: str | None = Field(default=None, max_length=100)
    salary: Decimal | None = Field(default=None, ge=0)


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: str
    department: str | None
    salary: Decimal | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
```

The project uses `Decimal` for salary and SQLAlchemy `Numeric(12, 2)` in
the database, which is appropriate for monetary values.

## 7. SQLAlchemy Terminology

SQLAlchemy provides ORM capabilities similar to Hibernate/JPA.

  ------------------------------------------------------------------------------
  Terminology                    Meaning              Java comparison
  ------------------------------ -------------------- --------------------------
  SQLAlchemy                     Python ORM/database  Hibernate/JPA
                                 toolkit              

  Engine                         Manages database     DataSource / connection
                                 connectivity and     pool
                                 connection pooling   

  Session                        Manages ORM database Hibernate Session /
                                 interactions and     EntityManager
                                 unit-of-work         
                                 operations           

  `sessionmaker`                 Factory for creating EntityManagerFactory
                                 sessions             concept

  `DeclarativeBase`              Base for declarative Base for JPA entity
                                 ORM models           mappings

  `Mapped`                       Type annotation for  Entity field mapping
                                 ORM-mapped           
                                 attributes           

  `mapped_column()`              Defines a mapped     `@Column`
                                 database column      

  `__tablename__`                Specifies database   `@Table(name = ...)`
                                 table name           

  `db.add()`                     Adds an object to    `persist()` concept
                                 the session          

  `db.commit()`                  Commits the current  Transaction commit
                                 transaction          

  `db.refresh()`                 Reloads object state Entity refresh
                                 from database        

  `db.get()`                     Retrieves an entity  `EntityManager.find()`
                                 by primary key       

  `db.delete()`                  Marks an entity for  `EntityManager.remove()`
                                 deletion             

  `Base.metadata.create_all()`   Creates missing      ORM schema-generation
                                 tables for           concept
                                 registered models    
  ------------------------------------------------------------------------------

### Database engine and session factory

``` python
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings

engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


class Base(DeclarativeBase):
    pass
```

Remember:

-   `engine` manages database connectivity and the connection pool.
-   `SessionLocal` is a factory that creates SQLAlchemy sessions.
-   A `Session` is used by application code to interact with the
    database.
-   `pool_pre_ping=True` checks a connection before using it, helping
    detect stale connections.

### ORM model

``` python
class Employee(Base):
    __tablename__ = "emp"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
```

`__tablename__` identifies the table. `Mapped` and `mapped_column()`
define mapped attributes and their database column configuration.

## 8. Dependency Injection and Database Session Lifecycle

Dependency Injection (DI) means that a component receives the objects it
needs instead of creating and managing every dependency itself.

The project uses a FastAPI dependency to provide and close a database
session:

``` python
from collections.abc import Generator
from sqlalchemy.orm import Session

from app.core.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
```

An API endpoint declares the dependency:

``` python
def get_all_employees(
    db: Session = Depends(get_db)
):
    return employee_service.get_all_employees(db)
```

  Term                   Meaning
  ---------------------- ----------------------------------------------------------
  Dependency Injection   Provides required objects to a component
  `Depends()`            Declares a FastAPI dependency
  Generator              A function that can yield values
  `yield`                Provides the session to the request dependency lifecycle
  `finally`              Runs cleanup code
  `db.close()`           Closes the session and releases its resources

The dependency manages the session lifecycle. The repository methods in
this project currently call `commit()` for write operations.

## 9. REST API and HTTP Terminology

  ---------------------------------------------------------------------
  Terminology                        Meaning
  ---------------------------------- ----------------------------------
  REST                               Architectural style for designing
                                     network APIs

  CRUD                               Create, Read, Update and Delete

  HTTP request                       Request sent by a client

  HTTP response                      Response returned by the server

  Endpoint                           API route/URL exposed by the
                                     application

  Path parameter                     Variable embedded in the URL path

  Request body                       Data sent by the client, commonly
                                     JSON

  Status code                        Numeric result of an HTTP request

  Serialization                      Converting application data into a
                                     transport format such as JSON

  Deserialization                    Converting incoming data into
                                     application objects
  ---------------------------------------------------------------------

### HTTP status codes used

  -----------------------------------------------------------------------
  Status                  Meaning                 Project usage
  ----------------------- ----------------------- -----------------------
  200 OK                  Request succeeded       GET and PUT

  201 Created             Resource created        POST

  204 No Content          Request succeeded with  DELETE
                          no response body        

  404 Not Found           Requested resource does Employee ID not found
                          not exist               

  422 Unprocessable       Request data failed     Invalid request body or
  Entity                  validation              parameters
  -----------------------------------------------------------------------

Example of a 404 response:

``` python
if employee is None:
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Employee with ID {employee_id} not found"
    )
```

## 10. Application Architecture Terminology

  ---------------------------------------------------------------------
  Terminology                        Responsibility
  ---------------------------------- ----------------------------------
  Layered architecture               Separates application
                                     responsibilities into layers

  Controller/API layer               Handles incoming HTTP requests and
                                     responses

  Service layer                      Contains business rules and
                                     coordinates operations

  Repository layer                   Encapsulates database access

  Model/Entity                       Represents a database record

  DTO                                Transfers data across
                                     application/API boundaries

  Configuration                      Manages application settings

  ORM                                Maps objects to relational
                                     database tables

  Connection pool                    Reuses database connections

  Exception handling                 Manages errors and failure
                                     responses

  Validation                         Checks incoming data against
                                     defined constraints
  ---------------------------------------------------------------------

## 11. Database Configuration

  Property          Value
  ----------------- ---------------
  Database          `employee_db`
  Table             `emp`
  Host              `localhost`
  Port              `5432`
  Database driver   Psycopg 3

Employee table:

  Column         Data type       Description
  -------------- --------------- -----------------------------
  `id`           BIGINT          Primary key, auto-increment
  `name`         VARCHAR(100)    Employee name
  `email`        VARCHAR(150)    Unique email address
  `department`   VARCHAR(100)    Employee department
  `salary`       NUMERIC(12,2)   Employee salary
  `created_at`   TIMESTAMP       Record creation timestamp

The connection URL is stored in `.env`:

``` dotenv
DATABASE_URL=postgresql+psycopg://<username>:<password>@localhost:5432/employee_db
```

Do not commit `.env` or credentials to Git.

## 12. Development Tools and Commands

  ----------------------------------------------------------------------
  Command/tool                        Purpose
  ----------------------------------- ----------------------------------
  `python3 -m venv .venv`             Creates a virtual environment

  `source .venv/bin/activate`         Activates the virtual environment

  `pip install -r requirements.txt`   Installs dependencies

  `python -m compileall app/`         Compiles Python files to check
                                      syntax

  `uvicorn app.main:app --reload`     Starts the FastAPI development
                                      server

  `psql`                              PostgreSQL command-line client

  Swagger UI                          Interactive API documentation and
                                      manual API testing

  `git add`                           Stages changes

  `git commit`                        Creates a Git commit
  ----------------------------------------------------------------------

### Useful application URLs

-   Application root: `http://127.0.0.1:8000/`
-   Health endpoint: `http://127.0.0.1:8000/health`
-   Swagger UI: `http://127.0.0.1:8000/docs`
-   ReDoc: `http://127.0.0.1:8000/redoc`

Health check:

``` bash
curl http://127.0.0.1:8000/health
```

Expected response:

``` json
{
  "status": "UP"
}
```

## 13. Important Concepts to Prioritize

For Python backend and FastAPI learning, prioritize these concepts:

1.  FastAPI and APIRouter
2.  REST API and HTTP methods
3.  Pydantic BaseModel and Field
4.  Request and response schemas
5.  Dependency Injection
6.  `Depends()`
7.  SQLAlchemy Engine and Session
8.  ORM and DeclarativeBase
9.  `Mapped` and `mapped_column()`
10. Session lifecycle and `yield`
11. Service and Repository patterns
12. CRUD operations
13. HTTPException and status codes
14. Python type hints
15. Uvicorn and ASGI

## 14. Knowledge Check

Use these questions to revise the concepts. Answers are included at the
end.

### Question 1

Which FastAPI mechanism is used to inject a database session into an
endpoint?

-   A. `BaseModel`
-   B. `Depends()`
-   C. `mapped_column()`
-   D. `create_engine()`

### Question 2

Which SQLAlchemy object is conceptually similar to a Hibernate Session?

-   A. Engine
-   B. Session
-   C. DeclarativeBase
-   D. Mapped

### Question 3

Which Pydantic schema is used for incoming employee creation data?

-   A. EmployeeResponse
-   B. EmployeeUpdate
-   C. EmployeeCreate
-   D. Employee

### Question 4

Which HTTP status code represents successful resource creation?

-   A. 200
-   B. 201
-   C. 204
-   D. 404

### Question 5

Which application layer should contain business rules?

-   A. API layer
-   B. Service layer
-   C. Repository layer
-   D. Database driver

### Answer key

  -----------------------------------------------------------------------
  Question                Correct answer          Explanation
  ----------------------- ----------------------- -----------------------
  1                       B --- `Depends()`       Provides the database
                                                  session to the endpoint

  2                       B --- Session           Manages SQLAlchemy ORM
                                                  database interactions

  3                       C --- EmployeeCreate    Validates incoming POST
                                                  request data

  4                       B --- 201               `201 Created` is
                                                  returned by the POST
                                                  endpoint

  5                       B --- Service layer     Contains business logic
                                                  and coordinates
                                                  repository operations
  -----------------------------------------------------------------------

## 15. Future Learning Roadmap

These topics are planned next; they are not yet implemented in the
current project.

  -----------------------------------------------------------------------
  Step                    Topic                   Objective
  ----------------------- ----------------------- -----------------------
  1                       Pytest and FastAPI      Automate testing of all
                          TestClient              five CRUD endpoints

  2                       Dependency Injection    Understand FastAPI
                                                  dependency lifecycle in
                                                  depth

  3                       SQLAlchemy improvements Learn transactions and
                                                  query patterns

  4                       Exception handling      Add consistent
                                                  application-wide error
                                                  handling

  5                       Logging                 Implement structured
                                                  application logging

  6                       Pagination and          Support larger employee
                          filtering               datasets

  7                       Database migrations     Manage schema changes
                                                  safely

  8                       GitHub Actions          Build a CI pipeline

  9                       Docker                  Containerize the
                                                  application

  10                      Authentication and      Secure API endpoints
                          authorization           with JWT

  11                      Production deployment   Deploy and operate the
                                                  application
  -----------------------------------------------------------------------

## 16. Key Takeaways

-   FastAPI is the framework used to expose REST endpoints.
-   Pydantic validates incoming request data and helps define response
    structures.
-   SQLAlchemy provides ORM-based database access.
-   `Engine` manages connectivity; `Session` manages ORM interactions.
-   `Depends()` provides dependencies such as database sessions to
    FastAPI endpoints.
-   The API, service and repository layers separate responsibilities.
-   PostgreSQL stores the employee records.
-   Swagger UI makes it easy to inspect and manually test API endpoints.
-   Manual CRUD testing is complete; automated testing is the next
    planned milestone.

**Project status:** Employee CRUD implementation and manual Swagger UI
testing completed.