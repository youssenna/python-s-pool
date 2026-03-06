# print() vs printf(): Output in Python

## What You Know (C)

```c
#include <stdio.h>

int main(void)
{
    int age = 25;
    char *name = "Alice";
    float height = 1.75;
    
    printf("Name: %s\n", name);
    printf("Age: %d\n", age);
    printf("Height: %.2f meters\n", height);
    printf("Name: %s, Age: %d\n", name, age);
    
    return 0;
}
```

**What you need to remember in C:**
- `#include <stdio.h>` — must import the library
- `%s`, `%d`, `%f` — format specifiers must match types exactly
- `\n` — must manually add newlines
- `.2f` — precision formatting
- Order of arguments must match order of `%` specifiers
- Wrong type = undefined behavior (crash or garbage)

---

## Python Way

```python
age = 25
name = "Alice"
height = 1.75

print("Name:", name)
print("Age:", age)
print("Height:", height, "meters")
print(f"Name: {name}, Age: {age}")
```

**What's different:**
- No `#include` — `print()` is built-in
- No format specifiers — Python figures out types
- Automatic newline at end
- Multiple arguments separated by commas (adds space between them)
- f-strings for embedding variables directly

---

## How print() Works Internally

```
┌─────────────────────────────────────────────────────────────────┐
│                         print(*args)                            │
├─────────────────────────────────────────────────────────────────┤
│  1. Takes any number of arguments                               │
│  2. Converts each to string using str()                         │
│  3. Joins them with a separator (default: space " ")            │
│  4. Adds an ending (default: newline "\n")                      │
│  5. Writes to stdout                                            │
└─────────────────────────────────────────────────────────────────┘

print("Hello", 42, 3.14)
       │       │    │
       ▼       ▼    ▼
    "Hello"  "42" "3.14"    ← Each converted to str()
       │       │    │
       └───┬───┴────┘
           ▼
    "Hello 42 3.14"         ← Joined with space
           │
           ▼
    "Hello 42 3.14\n"       ← Newline added
           │
           ▼
        stdout              ← Sent to terminal
```

---

## print() Parameters Deep Dive

```python
print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)
```

### Parameter 1: `*objects` — What to Print

The `*` means "any number of arguments":

```python
print()                      # Just prints newline
print("Hello")               # One thing
print("a", "b", "c")         # Three things → "a b c"
print(1, 2, 3, 4, 5)         # Five things → "1 2 3 4 5"
```

### Parameter 2: `sep` — Separator Between Items

**Default:** `' '` (space)

```python
print("a", "b", "c")              # a b c
print("a", "b", "c", sep="")      # abc
print("a", "b", "c", sep="-")     # a-b-c
print("a", "b", "c", sep="\n")    # a
                                   # b
                                   # c
```

**C comparison:** Like controlling what goes between your `%s` specifiers.

### Parameter 3: `end` — What Comes at the End

**Default:** `'\n'` (newline)

```python
print("Hello")                    # Hello
                                   # (cursor on new line)

print("Hello", end="")            # Hello(cursor stays here)

print("Hello", end=" ")           # Hello (cursor after space)

print("Loading", end="...")       # Loading...
```

**C comparison:** Like choosing whether to include `\n` in your format string.

**Use case:** Progress indicators

```python
print("Loading", end="")
print(".", end="")
print(".", end="")
print(".", end="")
print(" Done!")

# Output: Loading... Done!
```

### Parameter 4: `file` — Where to Write

**Default:** `sys.stdout` (terminal)

```python
import sys

# Normal print to terminal
print("To terminal")

# Print to error stream (like fprintf(stderr, ...) in C)
print("Error message!", file=sys.stderr)

# Print to a file
with open("output.txt", "w") as f:
    print("To file!", file=f)
```

### Parameter 5: `flush` — Force Immediate Output

**Default:** `False` (buffered)

```python
import time

# Without flush - might not appear immediately
print("Starting...", end="")
time.sleep(2)
print("Done!")

# With flush - appears immediately
print("Starting...", end="", flush=True)
time.sleep(2)
print("Done!")
```

**C comparison:** Like calling `fflush(stdout)` after `printf()`.

---

## Three Ways to Format Output

### Method 1: Comma Separation (Simple)

```python
name = "Alice"
age = 25

print("Name:", name, "Age:", age)
# Output: Name: Alice Age: 25
```

**Pros:** Easy, automatic spaces
**Cons:** Less control over exact format

### Method 2: String Concatenation (Explicit)

```python
name = "Alice"
age = 25

print("Name: " + name + ", Age: " + str(age))
# Output: Name: Alice, Age: 25
```

**Pros:** Full control
**Cons:** Must convert non-strings with `str()`, verbose

**Why `str(age)` is required:**
```
Memory Diagram:

"Name: "  ────► [ str object ]
   +      ────► Python asks: can str + int?
  age     ────► [ int object: 25 ]

Answer: NO! TypeError: can only concatenate str to str

Solution: str(age) creates a new str object

"Name: "  ────► [ str object ]
   +      ────► Now: str + str? YES!
str(age)  ────► [ str object: "25" ]
```

### Method 3: f-strings (Recommended) — Python 3.6+

```python
name = "Alice"
age = 25
height = 1.756

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Name: {name}, Age: {age}")
print(f"Height: {height:.2f} meters")  # 2 decimal places
```

**The `f` before the string makes it an f-string (formatted string literal).**

**How f-strings work:**
```
f"Name: {name}, Age: {age}"
   │      │          │
   │      │          └─── Variable inserted here
   │      └────────────── Variable inserted here
   └───────────────────── 'f' enables formatting

Python sees this and creates:
"Name: " + str(name) + ", Age: " + str(age)

But it's done internally, more efficiently!
```

---

## f-string Formatting Options

### Number Formatting

```python
x = 42
pi = 3.14159265

print(f"{x}")           # 42
print(f"{x:5}")         # "   42" (5 chars wide, right-aligned)
print(f"{x:<5}")        # "42   " (left-aligned)
print(f"{x:05}")        # "00042" (zero-padded)

print(f"{pi}")          # 3.14159265
print(f"{pi:.2f}")      # 3.14 (2 decimal places)
print(f"{pi:.4f}")      # 3.1416 (4 decimal places)
print(f"{pi:10.2f}")    # "      3.14" (10 chars wide, 2 decimals)
```

**C equivalent mapping:**

| C Format | Python f-string | Example |
|----------|-----------------|---------|
| `%d` | `{x}` | `42` |
| `%5d` | `{x:5}` | `   42` |
| `%-5d` | `{x:<5}` | `42   ` |
| `%05d` | `{x:05}` | `00042` |
| `%f` | `{x}` | `3.141593` |
| `%.2f` | `{x:.2f}` | `3.14` |
| `%10.2f` | `{x:10.2f}` | `      3.14` |
| `%s` | `{s}` | (just works) |

### Expressions Inside f-strings

```python
x = 10
y = 3

print(f"{x} + {y} = {x + y}")       # 10 + 3 = 13
print(f"{x} * {y} = {x * y}")       # 10 * 3 = 30
print(f"Is x > y? {x > y}")         # Is x > y? True
```

**You can put any expression inside `{}`!**

---

## Memory Diagram: What print() Doesn't Do

In C, `printf` doesn't store anything. In Python, `print` also doesn't store anything:

```python
result = print("Hello")
print(result)  # None
```

```
Memory Diagram:

print("Hello")  ──► Outputs "Hello\n" to stdout
      │
      └─► Returns None (nothing)

result ──► [ None object ]
```

`print()` is for **output only**. It returns `None` (Python's version of "nothing").

---

## Escape Characters (Same as C)

```python
print("Line 1\nLine 2")      # Newline
print("Tab\there")           # Tab
print("Quote: \"Hi\"")       # Escaped quotes
print("Backslash: \\")       # Escaped backslash
print('Single: \'')          # Escaped single quote
```

Or use raw strings (no escaping):
```python
print(r"C:\Users\name")      # C:\Users\name (backslashes preserved)
```

---

## Common Mistakes from C Programmers

### Mistake 1: Using `%` Format Specifiers

```python
# WRONG (C habit)
print("Value: %d" % 42)      # Works but outdated

# RIGHT (Python way)
print(f"Value: {42}")
print("Value:", 42)
```

### Mistake 2: Forgetting That print() Adds Newline

```python
# Expecting no newline like printf without \n
print("Hello")  # Adds newline automatically!

# If you don't want newline:
print("Hello", end="")
```

### Mistake 3: Trying to Concatenate Non-strings

```python
# WRONG
print("Age: " + 25)  # TypeError!

# RIGHT
print("Age:", 25)           # Using comma
print("Age: " + str(25))    # Explicit conversion
print(f"Age: {25}")         # f-string
```

---

## REPL Experiments

Try these in `python3`:

```python
# Basic print
>>> print("Hello")
Hello

# Multiple items
>>> print("a", "b", "c")
a b c

# Custom separator
>>> print("a", "b", "c", sep="-")
a-b-c

# No newline
>>> print("Hello", end=""); print(" World")
Hello World

# f-string
>>> name = "Python"
>>> print(f"Learning {name}!")
Learning Python!

# Check return value
>>> result = print("Hi")
Hi
>>> result
>>> type(result)
<class 'NoneType'>

# Formatting numbers
>>> pi = 3.14159
>>> print(f"{pi:.2f}")
3.14
```

---

## Summary: C printf vs Python print

| Aspect | C `printf` | Python `print` |
|--------|-----------|----------------|
| Import needed | `#include <stdio.h>` | None (built-in) |
| Format specifiers | Required (`%d`, `%s`) | Not needed |
| Type safety | None (UB on mismatch) | Automatic conversion |
| Newline | Manual `\n` | Automatic (use `end=""` to disable) |
| Multiple values | One format string | Comma-separated args |
| Return value | Number of chars | `None` |
| Modern formatting | N/A | f-strings |

**The Python Philosophy:** `print()` should "just work" for any type, with sensible defaults that cover 90% of use cases.
