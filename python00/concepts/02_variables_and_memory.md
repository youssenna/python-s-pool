# Variables and Memory: The Biggest Difference from C

## The C Mental Model

In C, a variable **IS** a piece of memory:

```c
int x = 42;
```

```
Stack Memory:
┌─────────────────────┐
│  Address: 0x7fff... │
│  Name: x            │
│  Value: 42          │ ◄── x IS this memory location
│  Size: 4 bytes      │
└─────────────────────┘

x = 100;  // We change the value INSIDE this box
```

The variable `x` is literally a 4-byte box on the stack. When you change `x`, you're changing what's stored in that exact memory location.

---

## The Python Mental Model

In Python, a variable is a **NAME** that **REFERS TO** an object:

```python
x = 42
```

```
Name Table:              Object in Memory:
┌───────────┐           ┌─────────────────┐
│  x  ──────────────────► int object      │
└───────────┘           │  value: 42      │
                        │  id: 140712...  │
                        └─────────────────┘

x is NOT the box. x is a LABEL pointing to the box.
```

**Key insight:** `x` doesn't contain `42`. `x` points to an object that contains `42`.

---

## What Happens When You "Change" a Variable?

### C Behavior

```c
int x = 42;
x = 100;
```

```
Step 1: int x = 42
┌──────────┐
│ x: 42    │  ◄── Memory allocated, value stored
└──────────┘

Step 2: x = 100
┌──────────┐
│ x: 100   │  ◄── SAME memory, value changed
└──────────┘
```

### Python Behavior

```python
x = 42
x = 100
```

```
Step 1: x = 42
                      ┌─────────────────┐
x ───────────────────►│ int object: 42  │
                      └─────────────────┘

Step 2: x = 100
                      ┌─────────────────┐
                      │ int object: 42  │  ◄── Still exists! (temporarily)
                      └─────────────────┘
                      ┌─────────────────┐
x ───────────────────►│ int object: 100 │  ◄── x now points HERE
                      └─────────────────┘

Step 3: Garbage Collection
                      ┌─────────────────┐
                      │ int object: 42  │  ◄── No references → deleted!
                      └─────────────────┘
                            ╳ (freed)
```

**In Python, you don't change the object. You make the name point to a NEW object.**

---

## Proof: Using `id()` to See Memory Addresses

```python
>>> x = 42
>>> id(x)
140712834567856

>>> x = 100
>>> id(x)
140712834569712    # DIFFERENT address! New object!
```

**`id()` returns the memory address of the object.** Different id = different object.

### Compare to C

In C, the address of `x` never changes:
```c
int x = 42;
printf("%p\n", &x);  // 0x7fff5fbff8ac
x = 100;
printf("%p\n", &x);  // 0x7fff5fbff8ac  (SAME address)
```

---

## Dynamic Typing: No Type Declarations

### C: Types are Fixed at Compile Time

```c
int x = 42;      // x is an int forever
x = 3.14;        // ERROR or truncated to 3
x = "hello";     // ERROR: incompatible types
```

### Python: Types Can Change

```python
x = 42           # x refers to an int
print(type(x))   # <class 'int'>

x = 3.14         # x now refers to a float
print(type(x))   # <class 'float'>

x = "hello"      # x now refers to a string
print(type(x))   # <class 'str'>
```

```
Memory Diagram (over time):

Time 1: x = 42
x ──────► [ int: 42 ]

Time 2: x = 3.14
x ──────► [ float: 3.14 ]
          [ int: 42 ]  ← garbage collected

Time 3: x = "hello"
x ──────► [ str: "hello" ]
          [ float: 3.14 ]  ← garbage collected
```

**The variable `x` has no type. The OBJECTS have types.** `x` is just a name tag.

---

## Everything is an Object

In C, primitives are just memory:
```c
int x = 42;     // Just 4 bytes of data
```

In Python, even integers are objects with methods:
```python
>>> x = 42
>>> type(x)
<class 'int'>

>>> x.bit_length()    # Integers have methods!
6                      # 42 in binary: 101010 (6 bits)

>>> (255).to_bytes(1, 'big')
b'\xff'               # Convert to bytes
```

```
C Memory (int x = 42):
┌────────────────┐
│  42 (raw bits) │   Just data, no metadata
└────────────────┘

Python Memory (x = 42):
┌─────────────────────────────────────┐
│  int object                         │
├─────────────────────────────────────┤
│  type: <class 'int'>                │
│  value: 42                          │
│  reference count: 1                 │
│  methods: bit_length(), to_bytes()  │
│  ... and more metadata              │
└─────────────────────────────────────┘
```

---

## Assignment Creates References, Not Copies

### C Behavior with Primitives

```c
int a = 42;
int b = a;   // b gets a COPY of 42
a = 100;     // Changing a doesn't affect b
printf("%d\n", b);  // Still 42
```

### Python Behavior with Immutable Objects

```python
a = 42
b = a        # b points to SAME object as a
a = 100      # a now points to new object
print(b)     # Still 42! The object 42 wasn't changed
```

```
Step 1: a = 42
a ──────► [ int: 42 ]

Step 2: b = a
a ──────┐
        ├───► [ int: 42 ]
b ──────┘

Step 3: a = 100
a ──────► [ int: 100 ]

b ──────► [ int: 42 ]    # b still points to old object
```

**BUT with mutable objects (lists), it's different!**

---

## Mutable vs Immutable Objects

### Immutable Objects (Can't Be Changed)
- `int`, `float`, `str`, `tuple`, `bool`
- Operations create NEW objects

```python
>>> s = "hello"
>>> id(s)
140712834500000

>>> s = s + " world"
>>> id(s)
140712834500100    # NEW object!
```

### Mutable Objects (Can Be Changed In Place)
- `list`, `dict`, `set`
- Operations modify the SAME object

```python
>>> lst = [1, 2, 3]
>>> id(lst)
140712834600000

>>> lst.append(4)
>>> id(lst)
140712834600000    # SAME object!
>>> lst
[1, 2, 3, 4]
```

---

## The Danger: Shared Mutable References

This is where C programmers get confused:

```python
a = [1, 2, 3]
b = a            # b points to SAME list
b.append(4)      # Modify through b
print(a)         # [1, 2, 3, 4] — a sees the change!
```

```
Memory Diagram:

Step 1: a = [1, 2, 3]
a ──────► [ list: [1, 2, 3] ]

Step 2: b = a
a ──────┐
        ├───► [ list: [1, 2, 3] ]
b ──────┘

Step 3: b.append(4)
a ──────┐
        ├───► [ list: [1, 2, 3, 4] ]   ◄── Modified IN PLACE
b ──────┘

Both a and b see the same modified list!
```

**C comparison:** Like two pointers pointing to the same memory. Modify through one, the other sees it.

### How to Make a True Copy

```python
a = [1, 2, 3]
b = a.copy()     # Creates a NEW list
# or: b = list(a)
# or: b = a[:]

b.append(4)
print(a)         # [1, 2, 3] — a is unchanged
print(b)         # [1, 2, 3, 4]
```

```
After b = a.copy():
a ──────► [ list: [1, 2, 3] ]

b ──────► [ list: [1, 2, 3] ]   ◄── DIFFERENT object, same values
```

---

## Python's Small Integer Caching

Python caches commonly used integers (-5 to 256):

```python
>>> a = 100
>>> b = 100
>>> id(a)
140712834567856
>>> id(b)
140712834567856    # SAME object! Cached.

>>> a = 1000
>>> b = 1000
>>> id(a)
140712834568000
>>> id(b)
140712834568100    # Different objects (not cached)
```

```
Small integers (cached):
a ──────┐
        ├───► [ int: 100 ]   (singleton)
b ──────┘

Large integers (not cached):
a ──────► [ int: 1000 ]
b ──────► [ int: 1000 ]      (different objects)
```

**Why?** Optimization. Small numbers are used so frequently that Python pre-creates them.

---

## Garbage Collection: No malloc/free!

### C: Manual Memory Management

```c
int *ptr = malloc(sizeof(int));  // You allocate
*ptr = 42;
free(ptr);                        // You must free!
// Forget to free = memory leak
// Use after free = crash
```

### Python: Automatic Garbage Collection

```python
x = [1, 2, 3]    # Python allocates
x = None         # Object becomes unreachable
                 # Python automatically frees it!
```

Python uses **reference counting**:

```
When you do: x = [1, 2, 3]
┌─────────────────────────────┐
│  list object                │
│  reference_count: 1         │  ◄── One name points to it
│  value: [1, 2, 3]           │
└─────────────────────────────┘

When you do: y = x
┌─────────────────────────────┐
│  list object                │
│  reference_count: 2         │  ◄── Two names point to it
│  value: [1, 2, 3]           │
└─────────────────────────────┘

When you do: x = None; y = None
┌─────────────────────────────┐
│  list object                │
│  reference_count: 0         │  ◄── No references!
│  value: [1, 2, 3]           │
└─────────────────────────────┘
              │
              ▼
         GARBAGE COLLECTED (freed automatically)
```

---

## Variable Naming Rules

```python
# Valid names
x = 1
my_variable = 2
myVariable = 3      # Works but not Pythonic
_private = 4        # Convention: "private"
MAX_SIZE = 100      # Convention: constant

# Invalid names
2nd_value = 1       # Can't start with number
my-var = 1          # No hyphens
my var = 1          # No spaces
class = 1           # Reserved keyword
```

**Pythonic convention:** Use `snake_case` for variables and functions, `UPPER_CASE` for constants.

---

## Multiple Assignment

Python has convenient assignment syntax:

```python
# Assign same value to multiple names
a = b = c = 0

# Multiple assignment (unpacking)
x, y = 10, 20

# Swap values (no temp variable needed!)
x, y = y, x    # In C, you'd need: temp = x; x = y; y = temp;
```

```
Memory after x, y = 10, 20:

x ──────► [ int: 10 ]
y ──────► [ int: 20 ]

After x, y = y, x:

x ──────► [ int: 20 ]  (now points to what y pointed to)
y ──────► [ int: 10 ]  (now points to what x pointed to)
```

---

## REPL Experiments

```python
# See how references work
>>> a = [1, 2, 3]
>>> b = a
>>> id(a) == id(b)
True

>>> b.append(4)
>>> a
[1, 2, 3, 4]

# Immutables are different
>>> x = "hello"
>>> y = x
>>> id(x) == id(y)
True

>>> x = x + " world"
>>> id(x) == id(y)
False               # x points to new object

# Check integer caching
>>> a = 256
>>> b = 256
>>> a is b          # 'is' checks if same object
True

>>> a = 257
>>> b = 257
>>> a is b
False

# Type changes
>>> x = 42
>>> type(x)
<class 'int'>
>>> x = "hello"
>>> type(x)
<class 'str'>
```

---

## Common Mistakes from C Programmers

### Mistake 1: Expecting `=` to Copy

```python
# WRONG expectation
a = [1, 2, 3]
b = a           # You might think b is a copy
b[0] = 999      # But this modifies a too!
print(a)        # [999, 2, 3] — Surprise!

# RIGHT way to copy
b = a.copy()
```

### Mistake 2: Using `==` Instead of `is`

```python
a = [1, 2, 3]
b = [1, 2, 3]

a == b    # True — same VALUE
a is b    # False — different OBJECTS

# 'is' checks id(), '==' checks value
```

### Mistake 3: Thinking Variables Have Types

```python
# WRONG thinking: "x is an integer variable"
x = 42

# RIGHT thinking: "x currently refers to an integer object"
x = "hello"  # Totally valid!
```

---

## Summary: C vs Python Variable Model

| Aspect | C | Python |
|--------|---|--------|
| Variable is | Memory location | Name/reference to object |
| Type belongs to | Variable | Object |
| Assignment | Copies value | Copies reference |
| Type can change | No (fixed) | Yes (dynamic) |
| Memory management | Manual (malloc/free) | Automatic (GC) |
| Primitives | Raw data | Objects with methods |
| Check identity | Pointer comparison | `is` operator |
| Check equality | `==` | `==` |

**The Big Mental Shift:**

```
C:      variable ═══ box containing value
Python: variable ──► label pointing to object
```

Understanding this difference is **the most important concept** for a C programmer learning Python.
