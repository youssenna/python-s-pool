# Strings: Immutability, Methods, and Slicing

## What You Know (C)

### C Strings: char Arrays with Null Terminator

```c
#include <stdio.h>
#include <string.h>

int main(void)
{
    char str[] = "Hello";  // Actually: ['H','e','l','l','o','\0']
    
    printf("Length: %lu\n", strlen(str));  // 5
    
    str[0] = 'J';  // Can modify individual characters
    printf("%s\n", str);  // "Jello"
    
    // String comparison
    if (strcmp(str, "Jello") == 0)
        printf("Equal!\n");
    
    // Concatenation (dangerous without enough space!)
    char buffer[20] = "Hello";
    strcat(buffer, " World");
    
    return 0;
}
```

**C string characteristics:**
- Array of `char` ending with `\0`
- Fixed size (buffer overflow danger)
- Mutable (can change characters)
- Must use `strcmp()` for comparison
- Must manage memory manually

---

## Python Strings: Immutable Objects

```python
s = "Hello"

print(len(s))      # 5 (no null terminator needed)

# s[0] = 'J'       # ERROR! Strings are immutable

# Create new string instead
s = "J" + s[1:]    # "Jello"

# Comparison (just use ==)
if s == "Jello":
    print("Equal!")

# Concatenation (safe, creates new string)
greeting = "Hello" + " World"
```

**Python string characteristics:**
- Objects, not arrays
- No null terminator
- **Immutable** (cannot change in place)
- Direct comparison with `==`
- Automatic memory management

---

## Immutability: The Key Difference

### C: Mutable Strings

```c
char s[] = "Hello";
s[0] = 'J';        // OK: modifies character in place
printf("%s", s);   // "Jello"
```

**Memory:**
```
s: [ 'H' | 'e' | 'l' | 'l' | 'o' | '\0' ]
        ↓
s: [ 'J' | 'e' | 'l' | 'l' | 'o' | '\0' ]   ← Same memory, changed content
```

### Python: Immutable Strings

```python
s = "Hello"
s[0] = 'J'  # TypeError: 'str' object does not support item assignment
```

**Why does Python prevent this?**

```python
# To "change" a string, create a new one:
s = "Hello"
print(id(s))       # 140234567890000

s = "J" + s[1:]    # Create new string
print(s)           # "Jello"
print(id(s))       # 140234567891000  ← DIFFERENT object!
```

**Memory diagram:**

```
Step 1: s = "Hello"
s ──────► [ str: "Hello" ]

Step 2: s = "J" + s[1:]
s ──────► [ str: "Jello" ]      ← NEW object
          [ str: "Hello" ]      ← Old object (garbage collected)
```

---

## Why Immutability?

### 1. Safety: No Accidental Modifications

```python
def process(text):
    # I can't accidentally modify the caller's string
    # Any "changes" create new objects
    return text.upper()

original = "hello"
result = process(original)
print(original)  # Still "hello" (unchanged!)
print(result)    # "HELLO"
```

### 2. Hashability: Strings Can Be Dictionary Keys

```python
# Because strings never change, they can be used as keys
phonebook = {
    "Alice": "555-1234",
    "Bob": "555-5678"
}
```

### 3. Memory Optimization: String Interning

```python
>>> a = "hello"
>>> b = "hello"
>>> a is b
True              # Same object in memory!
```

Python can safely share identical strings because they'll never be modified.

---

## String Creation

### Multiple Ways to Create Strings

```python
# Single quotes
s1 = 'Hello'

# Double quotes (same as single)
s2 = "Hello"

# Triple quotes (multi-line)
s3 = """This is
a multi-line
string"""

# Triple single quotes (also multi-line)
s4 = '''Another
multi-line
string'''

# Raw strings (backslashes are literal)
path = r"C:\Users\name\file.txt"  # No escaping needed
```

### Escape Characters (Same as C)

```python
print("Line 1\nLine 2")    # Newline
print("Tab\there")         # Tab
print("Quote: \"Hi\"")     # Escaped quote
print("Backslash: \\")     # Escaped backslash
```

---

## String Indexing

### C: Pointer Arithmetic

```c
char s[] = "Hello";
char first = s[0];     // 'H'
char last = s[4];      // 'o'
// s[5] would be '\0'
```

### Python: Direct Indexing + Negative Indices

```python
s = "Hello"

# Forward indexing (0-based, like C)
s[0]    # 'H'
s[1]    # 'e'
s[4]    # 'o'

# Negative indexing (Python feature!)
s[-1]   # 'o' (last character)
s[-2]   # 'l' (second to last)
s[-5]   # 'H' (first character)
```

**Index diagram:**

```
String: H   e   l   l   o
        │   │   │   │   │
Index:  0   1   2   3   4
       -5  -4  -3  -2  -1
```

**Memory model:**

```
s = "Hello"
s ──────► [ str object ]
          ┌───┬───┬───┬───┬───┐
          │ H │ e │ l │ l │ o │
          └───┴───┴───┴───┴───┘
            0   1   2   3   4
           -5  -4  -3  -2  -1
```

---

## String Slicing (No C Equivalent!)

### Basic Slicing: `s[start:stop]`

```python
s = "Hello, World!"

s[0:5]     # "Hello"  (index 0 to 4)
s[7:12]    # "World"  (index 7 to 11)
s[:5]      # "Hello"  (from start to 4)
s[7:]      # "World!" (from 7 to end)
s[:]       # "Hello, World!" (copy entire string)
```

**Slice rule:** `[start:stop]` includes start, excludes stop

```
String:  H  e  l  l  o  ,     W  o  r  l  d  !
Index:   0  1  2  3  4  5  6  7  8  9  10 11 12

s[0:5] = "Hello"
         ▲──────────▲
         start=0    stop=5 (not included)
```

### Slicing with Step: `s[start:stop:step]`

```python
s = "Hello, World!"

s[::2]      # "Hlo ol!"  (every 2nd character)
s[::3]      # "Hl r!"    (every 3rd character)
s[::-1]     # "!dlroW ,olleH" (reversed!)
s[5::-1]    # ",olleH" (from index 5, going backwards)
```

### Slice Memory Diagram

```
s = "Python"

s[0:4] creates a NEW string:

s ──────► [ "Python" ]
               │
s[0:4] ──► [ "Pyth" ]   ← New object (copy of slice)

Original unchanged!
```

---

## String Methods

### Methods Don't Modify, They Return New Strings

```python
s = "hello"

# WRONG expectation (from C mindset)
s.upper()      # Returns "HELLO"
print(s)       # Still "hello"!

# RIGHT way
s = s.upper()  # Reassign to capture result
print(s)       # "HELLO"
```

### Case Methods

```python
s = "hello World"

s.upper()       # "HELLO WORLD"
s.lower()       # "hello world"
s.capitalize()  # "Hello world" (first letter only)
s.title()       # "Hello World" (each word)
s.swapcase()    # "HELLO wORLD"
```

### Search Methods

```python
s = "Hello, World!"

s.find("World")     # 7 (index where found)
s.find("xyz")       # -1 (not found)

s.index("World")    # 7 (same as find)
s.index("xyz")      # ValueError: substring not found

"World" in s        # True (membership test)
"xyz" in s          # False

s.startswith("Hello")  # True
s.endswith("!")        # True

s.count("l")        # 3 (occurrences of 'l')
```

### Modification Methods (Return New Strings)

```python
s = "  Hello, World!  "

s.strip()           # "Hello, World!" (remove whitespace both ends)
s.lstrip()          # "Hello, World!  " (left only)
s.rstrip()          # "  Hello, World!" (right only)

s = "Hello, World!"
s.replace("World", "Python")  # "Hello, Python!"
s.replace("l", "L")           # "HeLLo, WorLd!" (all occurrences)
s.replace("l", "L", 1)        # "HeLlo, World!" (only first)
```

### Split and Join

```python
# Split: string → list
s = "one,two,three"
parts = s.split(",")  # ["one", "two", "three"]

s = "Hello World Python"
words = s.split()     # ["Hello", "World", "Python"] (split on whitespace)

# Join: list → string
parts = ["one", "two", "three"]
",".join(parts)       # "one,two,three"
" - ".join(parts)     # "one - two - three"
"".join(parts)        # "onetwothree"
```

**Join is a string method, not a list method:**
```python
# The separator string calls .join() with a list
",".join(["a", "b", "c"])  # "a,b,c"
```

### Checking Methods

```python
s = "Hello123"

s.isalpha()    # False (has digits)
s.isdigit()    # False (has letters)
s.isalnum()    # True (letters + digits only)

"12345".isdigit()  # True
"hello".isalpha()  # True
"hello".islower()  # True
"HELLO".isupper()  # True
"   ".isspace()    # True
```

---

## String Comparison

### C: Must Use strcmp()

```c
char s1[] = "hello";
char s2[] = "hello";

if (s1 == s2)           // WRONG! Compares addresses!
if (strcmp(s1, s2) == 0) // Correct
```

### Python: Just Use ==

```python
s1 = "hello"
s2 = "hello"

if s1 == s2:     # True (compares content)
    print("Equal!")

# For identity (same object):
if s1 is s2:     # Might be True (due to interning)
    print("Same object!")
```

### Lexicographic Comparison

```python
>>> "apple" < "banana"
True

>>> "Apple" < "apple"
True   # Uppercase letters have lower ASCII values

>>> "a" < "b"
True

>>> "10" < "9"
True   # String comparison, not numeric! "1" < "9"
```

---

## String Formatting (Three Ways)

### Method 1: Concatenation

```python
name = "Alice"
age = 25

message = "Name: " + name + ", Age: " + str(age)
# Must convert non-strings with str()
```

### Method 2: format() Method

```python
message = "Name: {}, Age: {}".format(name, age)
message = "Name: {0}, Age: {1}".format(name, age)
message = "Name: {n}, Age: {a}".format(n=name, a=age)
```

### Method 3: f-strings (Recommended, Python 3.6+)

```python
message = f"Name: {name}, Age: {age}"

# Can include expressions
message = f"Next year: {age + 1}"

# Formatting
pi = 3.14159
f"{pi:.2f}"       # "3.14"
f"{42:05d}"       # "00042"
```

---

## String and Memory

### String Interning

```python
>>> a = "hello"
>>> b = "hello"
>>> id(a)
140234567890000
>>> id(b)
140234567890000    # Same ID! Python reuses the object
>>> a is b
True
```

**Python automatically interns (caches) certain strings:**
- Small strings
- Strings that look like identifiers
- String literals in source code

### Concatenation Creates New Objects

```python
>>> s = "Hello"
>>> id(s)
140234567890000

>>> s = s + " World"
>>> id(s)
140234567891000    # New object!

>>> s += "!"
>>> id(s)
140234567892000    # Another new object!
```

**Memory diagram for concatenation:**

```
Step 1: s = "Hello"
s ──────► [ "Hello" ]

Step 2: s = s + " World"
s ──────► [ "Hello World" ]   ← NEW object
          [ "Hello" ]          ← Garbage collected

Step 3: s += "!"
s ──────► [ "Hello World!" ]  ← Another NEW object
          [ "Hello World" ]    ← Garbage collected
```

**For many concatenations, use join():**
```python
# Inefficient (creates many intermediate strings)
result = ""
for word in words:
    result += word + " "

# Efficient (creates one string)
result = " ".join(words)
```

---

## No Null Terminator

### C: Must Track Length or Use \0

```c
char s[] = "Hello";
// Memory: ['H', 'e', 'l', 'l', 'o', '\0']
//                                    ↑ null terminator
size_t len = strlen(s);  // 5 (doesn't count \0)
```

### Python: Length is Stored

```python
s = "Hello"
# Memory: str object with length=5 stored as metadata
len(s)  # 5 (instant, no scanning needed)
```

**Memory comparison:**

```
C string "Hello":
┌───┬───┬───┬───┬───┬────┐
│ H │ e │ l │ l │ o │ \0 │
└───┴───┴───┴───┴───┴────┘
strlen() must scan for \0 → O(n)

Python string "Hello":
┌─────────────────────────────┐
│  str object                 │
│  length: 5  ← stored!       │
│  data: H e l l o            │
└─────────────────────────────┘
len() just reads the field → O(1)
```

---

## Strings Can Contain Any Character

### C: Null Terminates String

```c
char s[] = "Hello\0World";
printf("%s", s);  // Only "Hello" (stops at \0)
```

### Python: Null is Just Another Character

```python
s = "Hello\0World"
print(s)        # "HelloWorld" (with invisible null)
print(len(s))   # 11 (includes the null character)
print(repr(s))  # "Hello\x00World" (shows the null)
```

---

## REPL Experiments

```python
# Immutability test
>>> s = "Hello"
>>> s[0] = 'J'
TypeError: 'str' object does not support item assignment

# Create new string instead
>>> s = "J" + s[1:]
>>> s
'Jello'

# Slicing
>>> s = "Python"
>>> s[0:3]
'Pyt'
>>> s[::-1]
'nohtyP'

# Methods return new strings
>>> s = "hello"
>>> s.upper()
'HELLO'
>>> s
'hello'

# Common methods
>>> "  hello  ".strip()
'hello'
>>> "hello world".split()
['hello', 'world']
>>> " ".join(['a', 'b', 'c'])
'a b c'

# Comparison
>>> "hello" == "hello"
True
>>> "apple" < "banana"
True

# Checking methods
>>> "123".isdigit()
True
>>> "abc".isalpha()
True

# f-strings
>>> name = "Python"
>>> f"Learning {name}!"
'Learning Python!'
```

---

## Common Mistakes from C Programmers

### Mistake 1: Trying to Modify in Place

```python
# WRONG (C habit)
s = "Hello"
s[0] = 'J'  # TypeError!

# RIGHT
s = "J" + s[1:]
```

### Mistake 2: Forgetting Methods Return New Strings

```python
# WRONG
s = "hello"
s.upper()
print(s)  # Still "hello"!

# RIGHT
s = s.upper()
print(s)  # "HELLO"
```

### Mistake 3: Using strlen() Mindset

```python
# Unnecessary (C habit of avoiding function calls)
length = len(s)
for i in range(length):
    ...

# Pythonic
for char in s:
    ...
```

### Mistake 4: Using strcmp() Pattern

```python
# Unnecessary
if s1 == s2:  # Just works! No strcmp needed
    ...
```

---

## Summary

| Aspect | C | Python |
|--------|---|--------|
| Type | `char[]` with `\0` | `str` object |
| Mutable | Yes | **No** (immutable) |
| Null terminator | Required | Not used |
| Length | `strlen()` scans O(n) | `len()` O(1) |
| Comparison | `strcmp()` | `==` |
| Concatenation | `strcat()` (dangerous) | `+` or `join()` |
| Index | `s[i]` | `s[i]` or `s[-i]` |
| Slice | Manual pointer math | `s[start:stop:step]` |
| Methods | `<string.h>` functions | Built-in methods |

**Key insight:** Python strings are **immutable objects**. Any operation that "changes" a string actually creates a new string object.
