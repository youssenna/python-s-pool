# Type Annotations: Optional Documentation, Not Enforcement

## What You Know (C)

### C: Types Are Required and Enforced

```c
int add(int a, int b)
{
    return a + b;
}

void greet(char *name)
{
    printf("Hello, %s!\n", name);
}

// Must match types:
add(5, 3);        // OK
add("hello", 3);  // COMPILE ERROR!
```

**C types:**
- Required on every variable and function
- Checked at compile time
- Wrong type = compilation failure
- Affects memory allocation

---

## Python Without Type Annotations

### Python: Dynamic Typing

```python
def add(a, b):
    return a + b

def greet(name):
    print(f"Hello, {name}!")

# Python doesn't check types:
add(5, 3)         # 8
add("Hello", " World")  # "Hello World" (string concatenation!)
add([1, 2], [3, 4])     # [1, 2, 3, 4] (list concatenation!)
```

**Python's philosophy:** "If it walks like a duck and quacks like a duck, it's a duck."

This is called **duck typing** — Python doesn't care about the type, only that the operations work.

---

## Type Annotations: Adding Hints

### Basic Syntax

```python
def add(a: int, b: int) -> int:
    return a + b

def greet(name: str) -> None:
    print(f"Hello, {name}!")
```

**Breakdown:**

```python
def add(a: int, b: int) -> int:
         │      │          │
         │      │          └── Return type annotation
         │      └── Parameter b is int
         └── Parameter a is int
```

---

## The Crucial Difference: Annotations Are IGNORED at Runtime

```python
def add(a: int, b: int) -> int:
    return a + b

# Python DOES NOT CHECK these at runtime:
result = add("Hello", " World")  # Works! Returns "Hello World"
print(result)                    # "Hello World"

# No error! Python ignores the annotations!
```

**Memory/Execution diagram:**

```
def add(a: int, b: int) -> int:
           │          │
           └──────────┴──── Python READS these
                            Python STORES these (as metadata)
                            Python IGNORES these during execution

add("Hello", " World")
    │
    └── Python just calls the function
        No type checking happens!
```

### Proof in REPL

```python
>>> def add(a: int, b: int) -> int:
...     return a + b
...
>>> add(5, 3)
8
>>> add("Hello", " World")  # No error!
'Hello World'
>>> add([1], [2])           # Still no error!
[1, 2]
```

---

## Why Use Type Annotations If Python Ignores Them?

### 1. Documentation

```python
# Without annotations - what does this take?
def process(data, config, limit):
    ...

# With annotations - crystal clear!
def process(data: list, config: dict, limit: int) -> bool:
    ...
```

### 2. IDE Support

Your editor (VS Code, PyCharm) reads annotations to provide:
- Autocomplete suggestions
- Error highlighting before you run
- Better refactoring tools

### 3. External Type Checkers (mypy)

```bash
# Install mypy
pip install mypy

# Check types without running code
mypy your_script.py
```

```python
# script.py
def add(a: int, b: int) -> int:
    return a + b

result = add("hello", "world")  # Type error!
```

```bash
$ mypy script.py
script.py:4: error: Argument 1 to "add" has incompatible type "str"; expected "int"
```

**mypy catches type errors, Python itself doesn't.**

---

## Common Type Annotations

### Basic Types

```python
# Built-in types
x: int = 42
y: float = 3.14
z: str = "hello"
flag: bool = True
nothing: None = None

# Function parameters and return
def greet(name: str) -> str:
    return f"Hello, {name}!"

def print_message(msg: str) -> None:  # None for no return
    print(msg)
```

### Container Types

```python
from typing import List, Dict, Tuple, Set, Optional

# Lists
numbers: List[int] = [1, 2, 3]
names: List[str] = ["Alice", "Bob"]

# Dictionaries
ages: Dict[str, int] = {"Alice": 25, "Bob": 30}

# Tuples (fixed length and types)
point: Tuple[int, int] = (10, 20)
record: Tuple[str, int, float] = ("Alice", 25, 1.75)

# Sets
unique_ids: Set[int] = {1, 2, 3}

# Optional (can be None)
maybe_name: Optional[str] = None
maybe_name = "Alice"  # Also valid
```

### Python 3.9+ Simplified Syntax

```python
# Python 3.9+: Can use built-in types directly
numbers: list[int] = [1, 2, 3]
ages: dict[str, int] = {"Alice": 25}
point: tuple[int, int] = (10, 20)

# No need for `from typing import List, Dict, Tuple`
```

---

## The `-> None` Return Type

### C: void Functions

```c
void greet(char *name)
{
    printf("Hello, %s!\n", name);
    // No return statement
}
```

### Python: -> None

```python
def greet(name: str) -> None:
    print(f"Hello, {name}!")
    # No return statement (implicitly returns None)
```

**What is `None`?**

```python
>>> def greet(name: str) -> None:
...     print(f"Hello, {name}!")
...
>>> result = greet("Alice")
Hello, Alice!
>>> result is None
True
>>> type(result)
<class 'NoneType'>
```

`None` is Python's "nothing" value — similar to `void` return in C, but it's an actual object.

---

## Variable Annotations

### C: Variable Declarations

```c
int count;
char *name;
float temperature;
```

### Python: Optional Variable Annotations

```python
# Without annotation (works fine)
count = 0
name = "Alice"
temperature = 98.6

# With annotation (also works, adds documentation)
count: int = 0
name: str = "Alice"
temperature: float = 98.6

# Declaration without assignment (rare in Python)
count: int  # Declares type but no value yet
```

---

## Function Signature Comparison

### C

```c
int calculate_area(int width, int height)
{
    return width * height;
}

char *format_message(char *name, int count)
{
    // ...
}
```

### Python with Annotations

```python
def calculate_area(width: int, height: int) -> int:
    return width * height

def format_message(name: str, count: int) -> str:
    return f"{name}: {count}"
```

### Mapping

| C | Python Annotation |
|---|-------------------|
| `int` | `int` |
| `float` / `double` | `float` |
| `char` | `str` (single character is still a string) |
| `char *` | `str` |
| `void` return | `-> None` |
| `int *` (array) | `list[int]` |

---

## Type Annotations Are Metadata

You can inspect annotations at runtime:

```python
def add(a: int, b: int) -> int:
    return a + b

# Access annotations
print(add.__annotations__)
# {'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}
```

**Memory diagram:**

```
add = function object
      ├── __name__ = "add"
      ├── __code__ = (bytecode)
      └── __annotations__ = {
              'a': int,
              'b': int,
              'return': int
          }
          ↑
          Just stored data!
          Python doesn't use this for type checking.
```

---

## Type Annotations vs C Type System

| Aspect | C Types | Python Type Annotations |
|--------|---------|-------------------------|
| Required | Yes | No (optional) |
| Checked | Compile time | Never (by Python) |
| Enforced | Yes (error on mismatch) | No (ignored at runtime) |
| Memory impact | Yes (affects allocation) | No (just metadata) |
| Purpose | Memory layout + safety | Documentation + tooling |
| External checker | Compiler | mypy, pyright, etc. |

---

## When to Use Type Annotations

### DO Use When:

1. **Writing library code** others will use
2. **Complex functions** where types aren't obvious
3. **Working in a team** for clarity
4. **Using IDE features** for better autocomplete
5. **Large projects** where type bugs are costly

### DON'T Worry About When:

1. **Quick scripts** or one-off code
2. **Simple, obvious functions**
3. **Learning Python** (focus on logic first)
4. **Exploratory data analysis**

---

## Complex Type Annotations (Advanced)

### Union Types (One of Several Types)

```python
from typing import Union

def process(data: Union[str, list]) -> None:
    if isinstance(data, str):
        print(f"String: {data}")
    else:
        print(f"List: {data}")

# Python 3.10+: Simpler syntax
def process(data: str | list) -> None:
    ...
```

### Callable Types (Functions as Parameters)

```python
from typing import Callable

def apply_operation(func: Callable[[int, int], int], a: int, b: int) -> int:
    return func(a, b)

# func is a function that takes (int, int) and returns int
```

### Any Type (Disable Checking)

```python
from typing import Any

def process(data: Any) -> Any:
    return data  # Could be anything
```

---

## REPL Experiments

```python
# Define annotated function
>>> def add(a: int, b: int) -> int:
...     return a + b
...

# Works with correct types
>>> add(5, 3)
8

# Also works with "wrong" types!
>>> add("Hello ", "World")
'Hello World'

# Check annotations
>>> add.__annotations__
{'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}

# None return type
>>> def greet(name: str) -> None:
...     print(f"Hello, {name}")
...
>>> result = greet("Python")
Hello, Python
>>> result is None
True

# Variable annotations
>>> x: int = 42
>>> x
42
>>> __annotations__
{'x': <class 'int'>}
```

---

## Common Mistakes from C Programmers

### Mistake 1: Expecting Type Enforcement

```python
# WRONG expectation
def add(a: int, b: int) -> int:
    return a + b

add("hello", "world")  # You expect an error
                       # Python: "That's fine!" *returns "helloworld"*
```

### Mistake 2: Using C Type Syntax

```python
# WRONG (C syntax)
int x = 42
def int add(int a, int b):
    return a + b

# RIGHT (Python syntax)
x: int = 42
def add(a: int, b: int) -> int:
    return a + b
```

### Mistake 3: Thinking Types Affect Behavior

```python
# Types don't change what Python does:
x: int = "hello"  # Works! x is a str, despite the annotation
print(type(x))    # <class 'str'>
```

---

## Summary

```
┌────────────────────────────────────────────────────────────────┐
│                  TYPE ANNOTATIONS SUMMARY                      │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  Syntax:                                                       │
│    def func(param: type, param2: type) -> return_type:        │
│                                                                │
│  What they ARE:                                                │
│    ✓ Documentation for humans and tools                       │
│    ✓ Hints for IDEs (autocomplete, error highlighting)        │
│    ✓ Metadata stored in __annotations__                       │
│    ✓ Input for type checkers (mypy, pyright)                  │
│                                                                │
│  What they ARE NOT:                                            │
│    ✗ Enforced by Python at runtime                            │
│    ✗ Required for Python to work                              │
│    ✗ Affecting memory allocation                              │
│    ✗ The same as C type declarations                          │
│                                                                │
│  Common types:                                                 │
│    int, float, str, bool, None                                │
│    list[int], dict[str, int], tuple[int, str]                 │
│    Optional[str] = str | None                                  │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

**Key insight:** Type annotations are **voluntary documentation**. They make your code clearer and enable better tooling, but Python itself ignores them completely at runtime.
