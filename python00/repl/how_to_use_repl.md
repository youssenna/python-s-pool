# Python REPL: Your Interactive Learning Lab

## What is the REPL?

**REPL** stands for **R**ead-**E**valuate-**P**rint-**L**oop.

It's an interactive shell where Python:
1. **Reads** what you type
2. **Evaluates** (executes) it immediately
3. **Prints** the result
4. **Loops** back, waiting for more input

### C Comparison: Why This is Revolutionary

In C, to test a simple expression, you need to:
```c
// test.c
#include <stdio.h>

int main(void)
{
    printf("%d\n", 5 + 3);  // Just to see: 8
    return 0;
}
```
Then: `gcc test.c -o test && ./test`

In Python REPL:
```
>>> 5 + 3
8
```
**Done.** No file. No compilation. Instant feedback.

---

## Starting the REPL

### Open Your Terminal

```bash
python3
```

You'll see something like:
```
Python 3.10.12 (main, Nov 20 2023, 15:14:05) [GCC 11.4.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

The `>>>` is your **prompt**. Python is waiting for your input.

### Exiting the REPL

```python
>>> exit()
```
Or press `Ctrl+D` (sends EOF, like in C).

---

## The Prompt Symbols

| Symbol | Meaning |
|--------|---------|
| `>>>` | Python is ready for a new command |
| `...` | Python is waiting for more input (multi-line) |

### Multi-line Example

```python
>>> if True:
...     print("Hello")
...
Hello
```

When you type `if True:` and press Enter, Python knows more is coming (because of the `:`), so it shows `...` until you finish the block.

**To finish a multi-line block:** Press Enter on an empty line.

---

## Essential REPL Functions for Learning

### 1. `type()` — What Kind of Thing Is This?

In C, you declare types. In Python, you discover them:

```python
>>> type(42)
<class 'int'>

>>> type(3.14)
<class 'float'>

>>> type("hello")
<class 'str'>

>>> type(True)
<class 'bool'>

>>> x = 100
>>> type(x)
<class 'int'>
```

**C equivalent concept:** Like asking "what type was this variable declared as?" but dynamically at runtime.

---

### 2. `id()` — Where Does This Live in Memory?

This returns the memory address (identity) of an object:

```python
>>> x = 42
>>> id(x)
140234567890  # Some number (your actual address will differ)

>>> y = 42
>>> id(y)
140234567890  # SAME address! Python reuses small integers

>>> z = 1000000
>>> w = 1000000
>>> id(z)
140234568000
>>> id(w)
140234568100  # Different! Large integers aren't cached
```

**Why this matters:**
```
Memory Diagram:

x ──────┐
        ▼
y ──────► [ int object: 42 ]   ◄── Same object in memory!

z ──────► [ int object: 1000000 ]
w ──────► [ int object: 1000000 ]  ◄── Different objects, same value
```

**C comparison:** Like `printf("%p", &x)` but for the object, not the variable.

---

### 3. `dir()` — What Can I Do With This?

Lists all attributes and methods of an object:

```python
>>> dir("hello")
['__add__', '__class__', ..., 'capitalize', 'center', 'count', 
 'encode', 'endswith', 'find', 'format', 'index', 'isalpha', 
 'isdigit', 'islower', 'isupper', 'join', 'lower', 'upper', ...]
```

Ignore the `__dunder__` methods for now. Focus on the readable ones like `upper`, `lower`, `capitalize`.

```python
>>> dir(42)
['__add__', ..., 'bit_length', 'conjugate', 'denominator', ...]
```

Even integers have methods in Python!

**C comparison:** Imagine if you could ask a variable "what functions work on you?"

---

### 4. `help()` — Documentation on Demand

```python
>>> help(print)
```
Shows full documentation for `print()`. Press `q` to exit.

```python
>>> help(str.upper)
```
Shows documentation for the string `upper()` method.

**Interactive help mode:**
```python
>>> help()
Welcome to Python 3.10's help utility!
...
help> print
(shows print documentation)
help> quit
```

---

## REPL Experiments by Concept

### Experiment 1: Variables Are References

```python
>>> a = [1, 2, 3]
>>> b = a           # b points to SAME list
>>> id(a)
140234560000
>>> id(b)
140234560000        # Same ID!

>>> b.append(4)     # Modify through b
>>> a               # a sees the change!
[1, 2, 3, 4]

>>> c = [1, 2, 3]   # New list, same values
>>> id(c)
140234561000        # Different ID!
```

```
Memory Diagram:

Before b.append(4):
a ──────┐
        ▼
b ──────► [ list: [1, 2, 3] ]

After b.append(4):
a ──────┐
        ▼
b ──────► [ list: [1, 2, 3, 4] ]   ◄── Both see the change!

c ──────► [ list: [1, 2, 3] ]      ◄── Separate object
```

---

### Experiment 2: Strings Are Immutable

```python
>>> s = "hello"
>>> id(s)
140234570000

>>> s = s + " world"
>>> s
'hello world'
>>> id(s)
140234571000        # Different ID! New object created!
```

```
Memory Diagram:

Step 1: s = "hello"
s ──────► [ str: "hello" ]

Step 2: s = s + " world"
s ──────► [ str: "hello world" ]   ◄── NEW object
          [ str: "hello" ]         ◄── Old object (will be garbage collected)
```

**C comparison:** Like `const char *` — you can't modify the characters, only point to a different string.

---

### Experiment 3: Type Conversion

```python
>>> x = "42"
>>> type(x)
<class 'str'>

>>> y = int(x)
>>> type(y)
<class 'int'>

>>> y + 10
52

>>> x + 10
TypeError: can only concatenate str (not "int") to str
```

**Lesson:** `input()` always returns `str`. You must convert explicitly.

---

### Experiment 4: Boolean Truthy/Falsy

```python
>>> bool(0)
False
>>> bool(1)
True
>>> bool(-1)
True        # Any non-zero number is truthy

>>> bool("")
False       # Empty string is falsy
>>> bool("hello")
True

>>> bool([])
False       # Empty list is falsy
>>> bool([1, 2, 3])
True

>>> bool(None)
False       # None is falsy
```

**C comparison:** Similar to C's "0 is false, non-zero is true" but extended to all types.

---

### Experiment 5: Operator Differences

```python
>>> 5 / 2       # True division (always float)
2.5

>>> 5 // 2      # Integer division (like C's /)
2

>>> 5 % 2       # Modulo (same as C)
1

>>> 2 ** 3      # Exponentiation (no equivalent in C!)
8

>>> "ha" * 3    # String repetition!
'hahaha'
```

---

### Experiment 6: Comparison Chaining

```python
>>> x = 5
>>> 1 < x < 10      # Python allows this!
True

>>> 1 < x and x < 10    # C would require this
True

>>> x = 15
>>> 1 < x < 10
False
```

**C comparison:** In C, `1 < x < 10` would be evaluated as `(1 < x) < 10`, which is `1 < 10` → `True` (wrong!).

---

## REPL Tips and Tricks

### 1. Underscore `_` — Last Result

```python
>>> 5 + 3
8
>>> _ * 2
16
>>> _
16
```

`_` holds the last printed result.

### 2. Quick Multi-line with Semicolons

```python
>>> x = 1; y = 2; z = 3
>>> x, y, z
(1, 2, 3)
```

Works, but not Pythonic. Use only in REPL for quick tests.

### 3. Check Python Version

```python
>>> import sys
>>> sys.version
'3.10.12 (main, Nov 20 2023, 15:14:05) [GCC 11.4.0]'
```

### 4. Clear the Screen

In the terminal (not in `>>>`):
```bash
clear
```

Or in Python:
```python
>>> import os
>>> os.system('clear')
```

---

## REPL vs Script Files

| REPL | Script File (.py) |
|------|-------------------|
| Immediate feedback | Run all at once |
| Good for testing | Good for real programs |
| Results auto-printed | Must use `print()` |
| No file needed | Need to save file |
| Lost when you exit | Permanent |

### Example Difference

**REPL:**
```python
>>> 5 + 3
8           # Automatically printed!
```

**Script (test.py):**
```python
5 + 3       # Nothing happens! No output
print(5 + 3)  # NOW it prints: 8
```

---

## Summary: Your Learning Workflow

1. **Read a concept** in the `concepts/` folder
2. **Open REPL:** `python3`
3. **Experiment** with the examples
4. **Use `type()`, `id()`, `dir()`, `help()`** to explore
5. **Try breaking things** — errors teach you!
6. **Exit:** `exit()` or `Ctrl+D`
7. **Write your exercise** in a `.py` file

The REPL is your **sandbox**. Make mistakes here, not in your submitted code!
