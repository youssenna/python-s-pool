# Program Entry Point: `if __name__ == "__main__"` 🚪

## The C Way

In C, you have a clear entry point:

```c
#include <stdio.h>

void helper_function(void) {
    printf("I'm a helper\n");
}

int main(void) {
    printf("Program starts here!\n");
    helper_function();
    return 0;
}
```

When you run this program:
1. The OS loads your executable
2. Execution **always** starts at `main()`
3. Functions like `helper_function` are only called if `main` calls them

---

## The Python Problem

Python doesn't have a `main()` function requirement. When you run a Python file, **every line executes from top to bottom**:

```python
# my_module.py
print("This runs immediately!")

def greet(name):
    print(f"Hello, {name}!")

print("This also runs immediately!")

greet("World")
```

Output:
```
This runs immediately!
This also runs immediately!
Hello, World!
```

### But What If Someone Imports Your Module?

```python
# another_file.py
import my_module  # This runs ALL the print statements!
```

Output:
```
This runs immediately!
This also runs immediately!
Hello, World!
```

**Problem:** You just wanted to import `greet()`, but all the other code ran too!

---

## The Solution: `if __name__ == "__main__"`

### What is `__name__`?

`__name__` is a special variable that Python sets automatically:

| Scenario | Value of `__name__` |
|----------|-------------------|
| Running the file directly (`python3 file.py`) | `"__main__"` |
| Importing the file (`import file`) | `"file"` (the module name) |

### How to Use It

```python
# my_module.py

def greet(name):
    """A reusable function."""
    print(f"Hello, {name}!")

def main():
    """Entry point for direct execution."""
    print("Running as main program!")
    greet("World")

# This block ONLY runs when executed directly
if __name__ == "__main__":
    main()
```

**Run directly:**
```bash
$ python3 my_module.py
Running as main program!
Hello, World!
```

**Import from another file:**
```python
# another_file.py
import my_module  # Nothing prints!

my_module.greet("Alice")  # Just use the function
```

Output:
```
Hello, Alice!
```

---

## Memory & Execution Diagram

### When Running Directly: `python3 my_module.py`

```
┌─────────────────────────────────────┐
│           Python Interpreter        │
├─────────────────────────────────────┤
│  1. Load my_module.py               │
│  2. Set __name__ = "__main__"       │
│  3. Execute line by line:           │
│     - Define greet() function       │
│     - Define main() function        │
│     - Check if __name__ == "__main__" │
│       → TRUE! Execute main()        │
└─────────────────────────────────────┘

MEMORY (Namespace):
┌─────────────────────────────────────┐
│ __name__  →  "__main__"             │
│ greet     →  <function greet>       │
│ main      →  <function main>        │
└─────────────────────────────────────┘
```

### When Importing: `import my_module`

```
┌─────────────────────────────────────┐
│           Python Interpreter        │
├─────────────────────────────────────┤
│  1. Load my_module.py               │
│  2. Set __name__ = "my_module"      │
│  3. Execute line by line:           │
│     - Define greet() function       │
│     - Define main() function        │
│     - Check if __name__ == "__main__" │
│       → FALSE! Skip the block       │
└─────────────────────────────────────┘

MEMORY (my_module namespace):
┌─────────────────────────────────────┐
│ __name__  →  "my_module"            │
│ greet     →  <function greet>       │
│ main      →  <function main>        │
└─────────────────────────────────────┘
```

---

## C Comparison Table

| Concept | C | Python |
|---------|---|--------|
| Entry point | `int main(void)` | `if __name__ == "__main__":` |
| Required? | Yes, exactly one `main` | No, optional convention |
| Purpose | OS knows where to start | Distinguish direct run vs import |
| Return value | `int` (exit code) | None (use `sys.exit()` if needed) |

---

## Common Patterns

### Pattern 1: Simple Script with Tests

```python
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

if __name__ == "__main__":
    # Quick tests when running directly
    print(f"add(2, 3) = {add(2, 3)}")
    print(f"multiply(4, 5) = {multiply(4, 5)}")
```

### Pattern 2: Main Function with Arguments

```python
import sys

def process_file(filename):
    print(f"Processing {filename}...")

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 script.py <filename>")
        sys.exit(1)
    
    process_file(sys.argv[1])

if __name__ == "__main__":
    main()
```

**C equivalent:**
```c
int main(int argc, char *argv[]) {
    if (argc < 2) {
        printf("Usage: %s <filename>\n", argv[0]);
        return 1;
    }
    process_file(argv[1]);
    return 0;
}
```

### Pattern 3: Module That Can Be Both Library and Script

```python
"""
utilities.py - A module of useful functions.

Can be imported: from utilities import helper
Can be run directly: python3 utilities.py
"""

def helper():
    """A function that can be imported and reused."""
    return "I'm helping!"

def demo():
    """Demonstrate the module's functionality."""
    print("=== Utilities Demo ===")
    print(helper())

if __name__ == "__main__":
    demo()
```

---

## Why This Pattern Matters

1. **Reusability**: Your code can be imported as a library
2. **Testing**: You can include test code that only runs when developing
3. **Clarity**: Makes it obvious what happens when the script is executed
4. **Professionalism**: This is the standard Python convention

---

## REPL Experiment

Open Python REPL and try:

```python
>>> __name__
'__main__'

>>> import math
>>> math.__name__
'math'

>>> import os
>>> os.__name__
'os'
```

The REPL itself is `__main__`, but imported modules have their own names!

---

## What About Multiple Files?

```
project/
├── main.py          ← Entry point
├── utils.py         ← Helper functions
└── calculator.py    ← Calculator module
```

**main.py:**
```python
from utils import helper
from calculator import add, subtract

def main():
    print(helper())
    print(f"5 + 3 = {add(5, 3)}")

if __name__ == "__main__":
    main()
```

**utils.py:**
```python
def helper():
    return "Utility function called"

# No if __name__ block needed if it's just a library
```

**calculator.py:**
```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

if __name__ == "__main__":
    # Optional: test the module directly
    print("Testing calculator...")
    print(f"add(2, 2) = {add(2, 2)}")
```

---

## Key Takeaways

1. `__name__` is set by Python automatically
2. `__name__ == "__main__"` is `True` only when running the file directly
3. Use this pattern to separate "importable" code from "executable" code
4. Define a `main()` function for clarity, then call it in the `if` block
5. This is the Python equivalent of C's `main()` function concept
