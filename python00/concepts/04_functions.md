# Functions in Python: def vs C Functions

## What You Know (C)

```c
// Function declaration (prototype)
int add(int a, int b);

// Function definition
int add(int a, int b)
{
    return a + b;
}

// Function with no return value
void greet(char *name)
{
    printf("Hello, %s!\n", name);
}

// Main function (entry point)
int main(void)
{
    int result = add(5, 3);
    greet("Alice");
    return 0;
}
```

**C function requirements:**
- Must declare return type (`int`, `void`, etc.)
- Must declare parameter types
- Prototype required if used before definition
- `main()` is the mandatory entry point
- `{}` braces define the function body
- `;` terminates statements

---

## Python Way

```python
def add(a, b):
    return a + b

def greet(name):
    print(f"Hello, {name}!")

# Just call them - no main() required
result = add(5, 3)
greet("Alice")
```

**Python differences:**
- `def` keyword starts a function
- No return type declaration
- No parameter type declarations
- No prototypes needed (but must define before use)
- No `main()` required
- Colon `:` + indentation define the body
- No semicolons

---

## Function Syntax Deep Dive

### C Function Anatomy

```c
int         add       (int a, int b)     { return a + b; }
│           │          │                   │
return      function   parameters         body (in braces)
type        name       (with types)
```

### Python Function Anatomy

```python
def         add       (a, b):             return a + b
│           │          │      │            │
keyword     function   params colon        body (indented)
'def'       name       (no types)
```

---

## How Python Finds Function Names

When you call a function, Python searches in order:

```
1. Local scope (inside current function)
      ↓
2. Enclosing scope (outer functions, if nested)
      ↓
3. Global scope (module level)
      ↓
4. Built-in scope (print, len, int, etc.)
```

This is called **LEGB Rule**: Local → Enclosing → Global → Built-in

```python
# Global scope
x = "global"

def outer():
    # Enclosing scope (for inner)
    x = "enclosing"
    
    def inner():
        # Local scope
        x = "local"
        print(x)  # Finds "local" first
    
    inner()

outer()  # Prints: local
```

**Memory/Scope Diagram:**

```
┌───────────────────────────────────────────┐
│  Built-in Scope                           │
│  (print, len, int, str, ...)              │
│  ┌───────────────────────────────────────┐│
│  │  Global Scope (module)                ││
│  │  x = "global"                         ││
│  │  ┌───────────────────────────────────┐││
│  │  │  Enclosing Scope (outer)          │││
│  │  │  x = "enclosing"                  │││
│  │  │  ┌───────────────────────────────┐│││
│  │  │  │  Local Scope (inner)          ││││
│  │  │  │  x = "local"                  ││││
│  │  │  │  print(x) ← searches outward  ││││
│  │  │  └───────────────────────────────┘│││
│  │  └───────────────────────────────────┘││
│  └───────────────────────────────────────┘│
└───────────────────────────────────────────┘
```

---

## Return Values

### C: Must Declare Return Type

```c
int square(int n)      // Returns int
{
    return n * n;
}

void print_hello(void) // Returns nothing
{
    printf("Hello\n");
}
```

### Python: Dynamic Return

```python
def square(n):
    return n * n       # Returns whatever type n * n produces

def print_hello():
    print("Hello")     # Implicitly returns None
```

### What Gets Returned?

```python
>>> def add(a, b):
...     return a + b
...
>>> result = add(5, 3)
>>> result
8

>>> def greet():
...     print("Hi")
...
>>> result = greet()
Hi
>>> result           # What's in result?
>>> print(result)
None                 # Functions without return give None
>>> type(result)
<class 'NoneType'>
```

**Memory Diagram:**

```
def greet():
    print("Hi")
    # No return statement

result = greet()

                  ┌──────────────────┐
result ──────────►│  None object     │
                  └──────────────────┘

None is Python's "nothing" value (like NULL but it's an actual object)
```

---

## Parameters and Arguments

### Terminology

```python
def greet(name):       # 'name' is a PARAMETER (in definition)
    print(f"Hi {name}")

greet("Alice")         # "Alice" is an ARGUMENT (in call)
```

### How Parameters Work (Memory)

```python
def double(x):
    return x * 2

result = double(5)
```

```
Step 1: Call double(5)
┌─────────────────────────────────────┐
│  Global Frame                       │
│  double ──► <function object>       │
│  result ──► (not yet assigned)      │
└─────────────────────────────────────┘

Step 2: Enter double(), create local frame
┌─────────────────────────────────────┐
│  double's Local Frame               │
│  x ──────────► [ int: 5 ]           │
└─────────────────────────────────────┘
┌─────────────────────────────────────┐
│  Global Frame                       │
│  double ──► <function object>       │
│  result ──► (not yet assigned)      │
└─────────────────────────────────────┘

Step 3: Compute x * 2, return
┌─────────────────────────────────────┐
│  double's Local Frame               │
│  x ──────────► [ int: 5 ]           │
│  return ─────► [ int: 10 ]          │
└─────────────────────────────────────┘

Step 4: Local frame destroyed, value returned
┌─────────────────────────────────────┐
│  Global Frame                       │
│  double ──► <function object>       │
│  result ──► [ int: 10 ]             │
└─────────────────────────────────────┘
```

---

## Default Parameters

**Python feature not in C:**

```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alice")              # Hello, Alice!
greet("Bob", "Hi")          # Hi, Bob!
greet("Charlie", "Hey")     # Hey, Charlie!
```

**C workaround (not elegant):**
```c
// C doesn't have default parameters
void greet(char *name, char *greeting)
{
    printf("%s, %s!\n", greeting, name);
}
// Must always pass both arguments
```

### Default Parameter Gotcha (Mutable Defaults)

```python
# DANGEROUS!
def append_to(element, lst=[]):
    lst.append(element)
    return lst

print(append_to(1))  # [1]
print(append_to(2))  # [1, 2] - Wait, what?!
```

**Why?** The default `[]` is created ONCE when the function is defined, not each time it's called!

```
Function definition time:
append_to ──► function object
              └── defaults: lst ──► [ empty list ]

First call: append_to(1)
              └── defaults: lst ──► [ list: [1] ]

Second call: append_to(2)
              └── defaults: lst ──► [ list: [1, 2] ]  ← SAME list!
```

**Fix:**
```python
def append_to(element, lst=None):
    if lst is None:
        lst = []
    lst.append(element)
    return lst
```

---

## Keyword Arguments

**Another Python feature:**

```python
def describe_person(name, age, city):
    print(f"{name} is {age} years old from {city}")

# Positional (like C)
describe_person("Alice", 25, "Paris")

# Keyword (Python feature)
describe_person(name="Bob", age=30, city="London")

# Mixed
describe_person("Charlie", city="Berlin", age=28)
```

**Why is this useful?** Readability and flexibility:

```python
# What does this mean?
create_file("data.txt", True, False, 0o644)

# Much clearer:
create_file("data.txt", binary=True, append=False, permissions=0o644)
```

---

## Functions are Objects

In Python, functions themselves are objects you can pass around:

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

# Store function in a variable
operation = add
print(operation(5, 3))  # 8

operation = subtract
print(operation(5, 3))  # 2

# Pass function as argument
def apply_operation(func, x, y):
    return func(x, y)

print(apply_operation(add, 10, 5))      # 15
print(apply_operation(subtract, 10, 5)) # 5
```

**Memory Diagram:**

```
def add(a, b):           add ──────────► [ function object ]
    return a + b                         │ code: a + b
                                         │ name: "add"
                                         └────────────────

operation = add          operation ────► [ function object ]
                                         (same object!)

apply_operation(add, 10, 5)
                │
                └── Pass the function object as an argument
```

**C comparison:** Like function pointers, but cleaner:
```c
// C function pointer
int (*operation)(int, int);
operation = &add;
```

---

## No Function Prototypes

### C: Need Prototypes for Forward References

```c
// This fails without prototype:
int main(void)
{
    foo();  // ERROR: 'foo' not declared
    return 0;
}

void foo(void)
{
    printf("Hello\n");
}
```

```c
// Fixed with prototype:
void foo(void);  // Prototype

int main(void)
{
    foo();  // OK now
    return 0;
}

void foo(void)
{
    printf("Hello\n");
}
```

### Python: Just Define Before Use

```python
# This works:
def main():
    foo()  # Defined below, but that's OK - not called yet

def foo():
    print("Hello")

main()  # Call after everything is defined
```

**Why it works:** Python doesn't execute function bodies until they're called. By the time `main()` is called, `foo()` is already defined.

```python
# This FAILS:
foo()  # Called before defined!

def foo():
    print("Hello")
```

---

## Local vs Global Variables

### C: Clear Distinction

```c
int global_var = 10;  // Global

void func(void)
{
    int local_var = 5;  // Local
    global_var = 20;    // Can modify global directly
}
```

### Python: Reading vs Writing

```python
global_var = 10

def func():
    print(global_var)   # CAN READ global (10)
    local_var = 5       # Creates LOCAL variable
    global_var = 20     # Creates NEW LOCAL! Doesn't modify global!

func()
print(global_var)       # Still 10!
```

**Why?** Assignment creates a local variable. To modify a global, use `global`:

```python
global_var = 10

def func():
    global global_var   # Declare intent to modify global
    global_var = 20     # NOW modifies global

func()
print(global_var)       # 20
```

**Memory Diagram:**

```
Without 'global' keyword:
┌──────────────────────────────────┐
│  Global Frame                    │
│  global_var ──► [ int: 10 ]      │
└──────────────────────────────────┘
┌──────────────────────────────────┐
│  func's Local Frame              │
│  global_var ──► [ int: 20 ]      │  ← NEW local variable!
└──────────────────────────────────┘

With 'global' keyword:
┌──────────────────────────────────┐
│  Global Frame                    │
│  global_var ──► [ int: 20 ]      │  ← Modified!
└──────────────────────────────────┘
┌──────────────────────────────────┐
│  func's Local Frame              │
│  (no global_var here)            │
└──────────────────────────────────┘
```

---

## No main() Required

### C: Everything Starts in main()

```c
// This does nothing - no main()
int add(int a, int b)
{
    return a + b;
}

// Need main() to do anything
int main(void)
{
    printf("%d\n", add(5, 3));
    return 0;
}
```

### Python: Runs Top to Bottom

```python
# This runs immediately:
print("Starting!")

def add(a, b):
    return a + b

result = add(5, 3)
print(result)

print("Done!")
```

```
Execution order:
1. print("Starting!")     → Output: Starting!
2. def add(...)           → Function defined (not called)
3. result = add(5, 3)     → Function called, result = 8
4. print(result)          → Output: 8
5. print("Done!")         → Output: Done!
```

### Optional main() Pattern

For scripts that might be imported as modules:

```python
def add(a, b):
    return a + b

def main():
    result = add(5, 3)
    print(result)

if __name__ == "__main__":
    main()
```

**What does `if __name__ == "__main__":` mean?**

```python
# When you RUN this file directly:
# __name__ == "__main__"  → True, main() runs

# When you IMPORT this file:
# __name__ == "module_name"  → False, main() doesn't run
```

---

## REPL Experiments

```python
# Define a function
>>> def greet(name):
...     return f"Hello, {name}!"
...

# Call it
>>> greet("Python")
'Hello, Python!'

# Functions return None by default
>>> def no_return():
...     x = 5
...
>>> result = no_return()
>>> print(result)
None

# Functions are objects
>>> type(greet)
<class 'function'>

>>> greet.__name__
'greet'

# Assign function to variable
>>> say_hi = greet
>>> say_hi("World")
'Hello, World!'

# Check scopes
>>> x = "global"
>>> def test():
...     x = "local"
...     print(x)
...
>>> test()
local
>>> print(x)
global
```

---

## Common Mistakes from C Programmers

### Mistake 1: Adding Return Types

```python
# WRONG (C habit)
int def add(a, b):
    return a + b

# RIGHT
def add(a, b):
    return a + b
```

### Mistake 2: Using Braces

```python
# WRONG
def add(a, b) {
    return a + b
}

# RIGHT (colon + indentation)
def add(a, b):
    return a + b
```

### Mistake 3: Expecting Modification of Arguments

```python
# WRONG expectation (C pass-by-pointer mental model)
def double_it(x):
    x = x * 2

num = 5
double_it(num)
print(num)  # Still 5! x was a local copy of the reference

# To "modify", return the new value
def double_it(x):
    return x * 2

num = 5
num = double_it(num)  # Reassign to num
print(num)  # 10
```

---

## Summary

| Aspect | C | Python |
|--------|---|--------|
| Keyword | None (just type) | `def` |
| Return type | Required | Not declared |
| Parameter types | Required | Not declared |
| Body delimiters | `{ }` | `:` + indentation |
| Default params | Not supported | Supported |
| Keyword args | Not supported | Supported |
| Prototypes | Required for forward ref | Not needed |
| Entry point | `main()` required | Runs top to bottom |
| Functions as objects | Function pointers | First-class objects |

```
C Function:
int add(int a, int b) { return a + b; }

Python Function:
def add(a, b):
    return a + b
```
