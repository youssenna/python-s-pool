# Conditionals: if/elif/else and Indentation as Syntax

## What You Know (C)

```c
int x = 10;

if (x > 5)
{
    printf("x is greater than 5\n");
}
else if (x > 0)
{
    printf("x is positive but not greater than 5\n");
}
else
{
    printf("x is zero or negative\n");
}
```

**C conditionals:**
- Parentheses `()` required around condition
- Braces `{}` define the block
- `else if` for additional conditions
- Condition can be any expression (0 = false, non-zero = true)

---

## Python Way

```python
x = 10

if x > 5:
    print("x is greater than 5")
elif x > 0:
    print("x is positive but not greater than 5")
else:
    print("x is zero or negative")
```

**Python differences:**
- No parentheses around condition (optional but usually omitted)
- Colon `:` instead of braces to start block
- **Indentation** defines the block (not optional styling!)
- `elif` instead of `else if`
- No braces `{}`

---

## Indentation IS Syntax (Critical!)

### In C, Indentation is Style

```c
// These are IDENTICAL to the compiler:

if (x > 5) { printf("big"); }

if (x > 5)
{
printf("big");
}

if (x > 5)
{
    printf("big");
}
```

### In Python, Indentation is Syntax

```python
# CORRECT (4 spaces)
if x > 5:
    print("big")

# WRONG - IndentationError
if x > 5:
print("big")

# WRONG - IndentationError (inconsistent)
if x > 5:
    print("big")
  print("another")  # 2 spaces instead of 4
```

**How Python parses indentation:**

```
Source code:
if x > 5:
    print("big")
    print("also big")
print("always runs")

Python's interpretation:
┌─────────────────────────────┐
│ if x > 5:                   │
│     ┌─────────────────────┐ │
│     │ print("big")        │ │ ← Inside the if block
│     │ print("also big")   │ │ ← Same indentation = same block
│     └─────────────────────┘ │
└─────────────────────────────┘
print("always runs")            ← Back to base indentation = outside if
```

---

## Indentation Rules

### Rule 1: Use 4 Spaces (Convention)

```python
# Good (4 spaces)
if condition:
    do_something()

# Works but not Pythonic (2 spaces)
if condition:
  do_something()

# Works but mixing causes errors
if condition:
    do_something()
  do_another()     # IndentationError!
```

### Rule 2: Be Consistent

```python
# BAD - mixing tabs and spaces (Python 3 error)
if condition:
    print("spaces")
	print("tab")    # ERROR!

# GOOD - all spaces
if condition:
    print("spaces")
    print("spaces")
```

### Rule 3: Increase Indent After Colon

```python
if x > 5:       # Colon signals: "block follows"
    print("a")  # MUST be indented
    print("b")  # Same level = same block
print("c")      # Back to original level = outside block
```

**Visual diagram:**

```
if x > 5:
│   ↓ Indent increases here
│   print("a")
│   print("b")
↓ Back to original level
print("c")
```

---

## Comparison Operators

| C | Python | Meaning |
|---|--------|---------|
| `==` | `==` | Equal to |
| `!=` | `!=` | Not equal to |
| `<` | `<` | Less than |
| `>` | `>` | Greater than |
| `<=` | `<=` | Less than or equal |
| `>=` | `>=` | Greater than or equal |

```python
>>> 5 == 5
True
>>> 5 != 3
True
>>> 10 > 5
True
>>> 3 >= 3
True
```

---

## Logical Operators: and, or, not

### C Uses Symbols

```c
if (x > 0 && x < 10)     // AND
if (x < 0 || x > 100)    // OR
if (!found)              // NOT
```

### Python Uses Words

```python
if x > 0 and x < 10:     # AND
if x < 0 or x > 100:     # OR
if not found:            # NOT
```

**Comparison:**

| C | Python | Meaning |
|---|--------|---------|
| `&&` | `and` | Both must be true |
| `\|\|` | `or` | At least one must be true |
| `!` | `not` | Inverts truth value |

```python
>>> True and True
True
>>> True and False
False
>>> True or False
True
>>> not True
False
>>> not False
True
```

---

## Comparison Chaining (Python Only!)

### C Trap

```c
int x = 5;
if (1 < x < 10)  // WRONG! This is (1 < x) < 10 → 1 < 10 → always true!
{
    printf("In range");  // Always executes for x > 1!
}
```

### Python Does It Right

```python
x = 5
if 1 < x < 10:   # Correct! Means: 1 < x AND x < 10
    print("In range")  # Only if x is between 1 and 10

x = 50
if 1 < x < 10:
    print("In range")  # Does NOT print
```

**How Python evaluates `1 < x < 10`:**

```
1 < x < 10
    │
    └── Internally becomes: (1 < x) and (x < 10)
    
For x = 5:
    (1 < 5) and (5 < 10)
       │           │
     True   and  True   → True

For x = 50:
    (1 < 50) and (50 < 10)
       │            │
     True    and  False  → False
```

---

## Truthy and Falsy Values

### C: 0 is False, Non-Zero is True

```c
if (0)     // False
if (1)     // True
if (-1)    // True
if (NULL)  // False
```

### Python: More Types Have Truth Values

```python
# Falsy values (evaluate to False):
if 0:         # False - zero
if 0.0:       # False - zero float
if "":        # False - empty string
if []:        # False - empty list
if {}:        # False - empty dict
if None:      # False - None
if False:     # False - obviously

# Truthy values (evaluate to True):
if 1:         # True - non-zero
if -1:        # True - non-zero
if "hello":   # True - non-empty string
if [1, 2]:    # True - non-empty list
if {"a": 1}:  # True - non-empty dict
if True:      # True - obviously
```

**Memory diagram for truthy/falsy:**

```
Python's bool() function determines truth value:

bool(0)         → False      (zero)
bool(42)        → True       (non-zero)
bool("")        → False      (empty string)
bool("hello")   → True       (non-empty string)
bool([])        → False      (empty list)
bool([1,2,3])   → True       (non-empty list)
bool(None)      → False      (None)
```

---

## Common Patterns

### Pattern 1: Checking Emptiness

```python
# C style (works but not Pythonic)
if len(my_list) > 0:
    print("List has items")

# Pythonic
if my_list:           # Non-empty list is truthy
    print("List has items")

# Checking for empty
if not my_list:       # Empty list is falsy
    print("List is empty")
```

### Pattern 2: Checking for None

```python
# C style
if x == None:
    print("x is None")

# Pythonic (preferred)
if x is None:         # Use 'is' for None comparison
    print("x is None")

if x is not None:
    print("x has a value")
```

**Why `is` instead of `==`?**

```python
>>> x = None
>>> x == None
True
>>> x is None
True

# BUT - 'is' checks identity (same object in memory)
# '==' checks equality (might be overridden by custom classes)

# None is a singleton - there's only ONE None object
# Using 'is' is more precise and slightly faster
```

---

## Single-Line Conditionals

### C: Can Omit Braces for Single Statement

```c
if (x > 5)
    printf("big");  // Single statement, no braces needed
```

### Python: Can Use Same Line for Simple Cases

```python
# Multi-line (standard)
if x > 5:
    print("big")

# Single line (simple cases only)
if x > 5: print("big")

# Ternary expression (like C's ?:)
# C:      result = (x > 5) ? "big" : "small";
# Python:
result = "big" if x > 5 else "small"
```

---

## Ternary Conditional Expression

### C: `condition ? value_if_true : value_if_false`

```c
int max = (a > b) ? a : b;
```

### Python: `value_if_true if condition else value_if_false`

```python
max_val = a if a > b else b
```

**Note the different order!**

```
C:      condition  ?  true_val  :  false_val
Python: true_val  if  condition  else  false_val
```

```python
>>> age = 20
>>> status = "adult" if age >= 18 else "minor"
>>> status
'adult'

>>> age = 15
>>> status = "adult" if age >= 18 else "minor"
>>> status
'minor'
```

---

## Nested Conditionals

### C Style

```c
if (x > 0)
{
    if (x > 10)
    {
        printf("x > 10\n");
    }
    else
    {
        printf("0 < x <= 10\n");
    }
}
else
{
    printf("x <= 0\n");
}
```

### Python Style

```python
if x > 0:
    if x > 10:
        print("x > 10")
    else:
        print("0 < x <= 10")
else:
    print("x <= 0")
```

**Indentation shows nesting:**

```
if x > 0:
│   if x > 10:
│   │   print("x > 10")      ← 8 spaces (nested inside both ifs)
│   else:
│   │   print("0 < x <= 10") ← 8 spaces
else:
│   print("x <= 0")          ← 4 spaces (nested inside outer else)
```

---

## No Switch/Case (Until Python 3.10)

### C: switch Statement

```c
switch (day) {
    case 1:
        printf("Monday");
        break;
    case 2:
        printf("Tuesday");
        break;
    default:
        printf("Other day");
}
```

### Python < 3.10: Use if/elif/else

```python
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
else:
    print("Other day")
```

### Python 3.10+: match Statement (Structural Pattern Matching)

```python
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case _:
        print("Other day")
```

---

## Common Indentation Errors

### Error 1: Forgetting to Indent

```python
if x > 5:
print("big")    # IndentationError: expected an indented block
```

### Error 2: Inconsistent Indentation

```python
if x > 5:
    print("a")
  print("b")    # IndentationError: unindent does not match
```

### Error 3: Mixing Tabs and Spaces

```python
if x > 5:
    print("spaces")
	print("tab")   # TabError: inconsistent use of tabs and spaces
```

**Fix:** Configure your editor to insert 4 spaces when you press Tab.

---

## The `pass` Statement

When you need an empty block:

```python
# WRONG - block can't be empty
if x > 5:
# SyntaxError: expected an indented block

# RIGHT - use pass as placeholder
if x > 5:
    pass  # Do nothing for now
```

**C equivalent:**
```c
if (x > 5)
{
    ;  // Empty statement
}
```

---

## REPL Experiments

```python
# Basic if
>>> x = 10
>>> if x > 5:
...     print("big")
...
big

# if/else
>>> if x > 20:
...     print("huge")
... else:
...     print("not huge")
...
not huge

# elif
>>> if x > 20:
...     print("huge")
... elif x > 5:
...     print("big")
... else:
...     print("small")
...
big

# Truthy/Falsy
>>> if "hello":
...     print("non-empty string is truthy")
...
non-empty string is truthy

>>> if []:
...     print("this won't print")
... else:
...     print("empty list is falsy")
...
empty list is falsy

# Comparison chaining
>>> x = 5
>>> 1 < x < 10
True
>>> 1 < x < 3
False

# Ternary
>>> "yes" if True else "no"
'yes'
>>> "adult" if 15 >= 18 else "minor"
'minor'
```

---

## Common Mistakes from C Programmers

### Mistake 1: Using Parentheses (Not Wrong, Just Unusual)

```python
# Works, but not Pythonic
if (x > 5):
    print("big")

# Pythonic (no parens needed)
if x > 5:
    print("big")
```

### Mistake 2: Using Braces

```python
# WRONG
if x > 5 {
    print("big")
}

# RIGHT
if x > 5:
    print("big")
```

### Mistake 3: Using && and || 

```python
# WRONG
if x > 0 && x < 10:

# RIGHT
if x > 0 and x < 10:
```

### Mistake 4: Using `=` Instead of `==`

```python
# In C, this is a common bug:
# if (x = 5)  // Assignment, not comparison! Always true.

# In Python, this is a SYNTAX ERROR:
>>> if x = 5:
SyntaxError: invalid syntax

# Python protects you from this bug!
```

### Mistake 5: Forgetting the Colon

```python
# WRONG
if x > 5
    print("big")

# RIGHT
if x > 5:
    print("big")
```

---

## Summary

| Aspect | C | Python |
|--------|---|--------|
| Condition wrapper | `( )` required | `( )` optional |
| Block delimiter | `{ }` | `:` + indentation |
| Additional condition | `else if` | `elif` |
| Logical AND | `&&` | `and` |
| Logical OR | `\|\|` | `or` |
| Logical NOT | `!` | `not` |
| Comparison chain | Broken (`1<x<10` wrong) | Works correctly |
| Ternary | `cond ? a : b` | `a if cond else b` |
| Switch/case | `switch` | `if/elif` or `match` (3.10+) |
| Empty block | `{ }` or `;` | `pass` |

**The Big Difference:** In Python, **whitespace is not just style, it's syntax**. Your indentation defines your program's structure.
