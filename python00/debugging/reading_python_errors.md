# Reading Python Errors: A C Programmer's Guide

## The Glorious Difference: Python Tells You What's Wrong

### C Error Experience

In C, when something goes wrong at runtime:
```c
int main(void)
{
    int *ptr = NULL;
    *ptr = 42;  // Dereferencing NULL pointer
    return 0;
}
```

Output:
```
Segmentation fault (core dumped)
```

**That's it.** No line number. No explanation. Just pain.

### Python Error Experience

```python
def divide(a, b):
    return a / b

def calculate():
    result = divide(10, 0)
    return result

calculate()
```

Output:
```
Traceback (most recent call last):
  File "test.py", line 8, in <module>
    calculate()
  File "test.py", line 5, in calculate
    result = divide(10, 0)
  File "test.py", line 2, in divide
    return a / b
ZeroDivisionError: division by zero
```

**Python tells you:**
- Exactly which file
- Exactly which line
- The entire call stack (how you got there)
- What type of error
- A human-readable message

---

## Anatomy of a Python Traceback

```
Traceback (most recent call last):      ← "Here's what happened"
  File "test.py", line 8, in <module>   ← Where execution started
    calculate()                          ← The actual code on that line
  File "test.py", line 5, in calculate  ← Function that was called
    result = divide(10, 0)               ← The actual code
  File "test.py", line 2, in divide     ← Where error occurred
    return a / b                         ← THE PROBLEM LINE
ZeroDivisionError: division by zero     ← Error type + message
```

### Key Rule: Read From BOTTOM to TOP

```
┌─────────────────────────────────────────┐
│  Traceback (most recent call last):     │  ← Start of trace
│    File "test.py", line 8, in <module>  │  ← First call (least specific)
│      calculate()                        │
│    File "test.py", line 5, in calculate │
│      result = divide(10, 0)             │
│    File "test.py", line 2, in divide    │  ← ⬅ READ THIS FIRST
│      return a / b                       │  ← ⬅ THE ACTUAL PROBLEM
│  ZeroDivisionError: division by zero    │  ← ⬅ WHAT WENT WRONG
└─────────────────────────────────────────┘
                    ▲
                    │
            START READING HERE
```

---

## Common Python Errors (Mapped to C Concepts)

### 1. `SyntaxError` — Like C Compile Errors

**When:** Python can't even understand your code (before running)

```python
>>> if True
  File "<stdin>", line 1
    if True
          ^
SyntaxError: expected ':'
```

**C equivalent:** Compile error like "expected ';' before..."

**Common causes:**
- Missing colon `:` after `if`, `for`, `while`, `def`
- Mismatched parentheses/brackets
- Wrong indentation mixing tabs and spaces

---

### 2. `IndentationError` — No C Equivalent (Unique to Python!)

**When:** Your indentation is wrong

```python
>>> def hello():
... print("hi")
  File "<stdin>", line 2
    print("hi")
    ^
IndentationError: expected an indented block after function definition
```

**Why this exists:** In Python, **indentation IS syntax**, not style.

```python
# WRONG - no indentation after :
def hello():
print("hi")

# CORRECT - 4 spaces indentation
def hello():
    print("hi")
```

**C comparison:** Imagine if forgetting `{` after a function header was a runtime error, not a compile error.

---

### 3. `NameError` — Undeclared Variable

**When:** You use a name that doesn't exist

```python
>>> print(x)
NameError: name 'x' is not defined

>>> pritn("hello")  # Typo!
NameError: name 'pritn' is not defined
```

**C equivalent:** "undeclared identifier" at compile time

**Common causes:**
- Typos in variable names
- Using a variable before assigning it
- Typos in function names

---

### 4. `TypeError` — Wrong Type for Operation

**When:** You try to do something a type doesn't support

```python
>>> "hello" + 5
TypeError: can only concatenate str (not "int") to str

>>> len(42)
TypeError: object of type 'int' has no len()

>>> "hello"()
TypeError: 'str' object is not callable
```

**C equivalent:** Passing `int` to a function expecting `char*` (but C might let you do it with a warning!)

**Memory Diagram for "hello" + 5:**
```
"hello"  ────► [ str object ]
                    │
    + ──────────────┤  Python asks: can str + int?
                    │  Answer: NO!
   5  ────► [ int object ]
```

**Fix:** Convert types explicitly:
```python
>>> "hello" + str(5)
'hello5'
>>> int("10") + 5
15
```

---

### 5. `ValueError` — Right Type, Wrong Value

**When:** Type is correct but value is inappropriate

```python
>>> int("hello")
ValueError: invalid literal for int() with base 10: 'hello'

>>> int("3.14")
ValueError: invalid literal for int() with base 10: '3.14'
```

**C equivalent:** Like `atoi("hello")` returning 0 silently — but Python tells you!

**Fix:**
```python
>>> int("42")      # Works - valid integer string
42
>>> float("3.14")  # Use float for decimals
3.14
```

---

### 6. `IndexError` — Array Out of Bounds

**When:** You access an index that doesn't exist

```python
>>> lst = [1, 2, 3]
>>> lst[10]
IndexError: list index out of range

>>> s = "hello"
>>> s[100]
IndexError: string index out of range
```

**C equivalent:** Accessing `arr[10]` when array has 3 elements. **But C gives you garbage or segfault, Python stops you!**

```
Memory Diagram:

lst = [1, 2, 3]

Index:    0    1    2
        ┌────┬────┬────┐
        │ 1  │ 2  │ 3  │
        └────┴────┴────┘
                        ▲
lst[10] ────────────────╳  Index 10 doesn't exist!
```

---

### 7. `KeyError` — Dictionary Key Not Found

**When:** You access a dict key that doesn't exist

```python
>>> d = {"name": "Alice", "age": 25}
>>> d["height"]
KeyError: 'height'
```

**C equivalent:** No direct equivalent. Like accessing a struct field that doesn't exist.

---

### 8. `AttributeError` — Object Doesn't Have That Attribute

**When:** You call a method or access an attribute that doesn't exist

```python
>>> x = 42
>>> x.append(5)
AttributeError: 'int' object has no attribute 'append'

>>> "hello".push("!")
AttributeError: 'str' object has no attribute 'push'
```

**C equivalent:** Calling a function that doesn't exist (compile error in C, runtime in Python)

**Debug tip:** Use `dir(object)` to see what attributes exist:
```python
>>> dir("hello")
[..., 'upper', 'lower', 'capitalize', ...]  # 'push' is not here!
```

---

### 9. `ZeroDivisionError` — Division by Zero

**When:** You divide by zero

```python
>>> 10 / 0
ZeroDivisionError: division by zero

>>> 10 // 0
ZeroDivisionError: integer division or modulo by zero

>>> 10 % 0
ZeroDivisionError: integer division or modulo by zero
```

**C equivalent:** Undefined behavior in C (might crash, might give garbage). Python stops execution and tells you.

---

### 10. `RecursionError` — Stack Overflow

**When:** Recursion goes too deep (default limit: ~1000 calls)

```python
>>> def forever():
...     return forever()
...
>>> forever()
RecursionError: maximum recursion depth exceeded
```

**C equivalent:** Segfault from stack overflow

**Memory Diagram:**
```
Call Stack:
┌─────────────────┐
│  forever()      │  ← Call 1000
├─────────────────┤
│  forever()      │  ← Call 999
├─────────────────┤
│       ...       │
├─────────────────┤
│  forever()      │  ← Call 1
├─────────────────┤
│  main module    │
└─────────────────┘
        │
        ▼
   STACK FULL → RecursionError
```

---

## Error Comparison Table

| Python Error | C Equivalent | When It Happens |
|--------------|--------------|-----------------|
| `SyntaxError` | Compile error | Code is malformed |
| `IndentationError` | No equivalent | Wrong whitespace |
| `NameError` | Undeclared identifier | Unknown name used |
| `TypeError` | Type mismatch | Wrong type for operation |
| `ValueError` | Invalid argument | Right type, wrong value |
| `IndexError` | Buffer overflow/segfault | Out of bounds access |
| `KeyError` | No equivalent | Dict key not found |
| `AttributeError` | Unknown function | Method doesn't exist |
| `ZeroDivisionError` | Undefined behavior | Divide by zero |
| `RecursionError` | Stack overflow | Too many recursive calls |

---

## Debugging Workflow

### Step 1: Read the Error Type (Last Line)

```
ZeroDivisionError: division by zero
^^^^^^^^^^^^^^^^^^  ^^^^^^^^^^^^^^^^
    Error Type         Message
```

### Step 2: Find the Line Number (Second to Last)

```
  File "test.py", line 2, in divide
                  ^^^^^^^
                 THE LINE!
```

### Step 3: Look at the Code Shown

```
    return a / b
    ^^^^^^^^^^^^
  What Python tried to execute
```

### Step 4: Trace Back if Needed

Go up the traceback to see how you got there:
```
calculate() called divide() which failed
```

---

## REPL Experiments: Triggering Errors on Purpose

Open `python3` and try these to understand errors:

```python
# NameError
>>> print(undefined_variable)

# TypeError
>>> "5" + 5

# ValueError
>>> int("not a number")

# IndexError
>>> [1, 2, 3][100]

# ZeroDivisionError
>>> 1 / 0

# AttributeError
>>> (42).upper()
```

**Learning by breaking things is one of the best ways to understand!**

---

## Error Prevention Tips

### 1. Type Conversion Validation

```python
# Risky
num = int(input("Enter number: "))  # Crashes if user types "hello"

# Safer (you'll learn try/except later)
user_input = input("Enter number: ")
if user_input.isdigit():
    num = int(user_input)
else:
    print("That's not a number!")
```

### 2. Check Before Access

```python
# Risky
lst = [1, 2, 3]
print(lst[index])  # Might crash

# Safer
if index < len(lst):
    print(lst[index])
```

### 3. Use the REPL First

Test expressions in the REPL before putting them in your code.

---

## Summary

| C World | Python World |
|---------|--------------|
| Segmentation fault | Detailed traceback |
| Core dumped | Error type + message |
| Debug with GDB | Read the error! |
| Happens silently | Explicit and loud |

Python errors are **your friend**. They tell you exactly what went wrong, where, and often hint at how to fix it. Unlike C's silent failures or cryptic crashes, Python wants you to succeed.

**Golden Rule:** When you see an error, **read it from the bottom up**.
