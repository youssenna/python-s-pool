# Loops: for, while, and Why There's No i++

## What You Know (C)

### C for Loop

```c
// Print 0 to 4
for (int i = 0; i < 5; i++)
{
    printf("%d\n", i);
}

// Print 1 to 5
for (int i = 1; i <= 5; i++)
{
    printf("%d\n", i);
}

// Count by 2
for (int i = 0; i < 10; i += 2)
{
    printf("%d\n", i);
}
```

**C for loop structure:** `for (initialization; condition; increment)`

### C while Loop

```c
int i = 0;
while (i < 5)
{
    printf("%d\n", i);
    i++;
}
```

---

## Python for Loop: Iteration, Not Counting

### Fundamental Difference

**C `for`:** A counting mechanism with init/condition/increment

**Python `for`:** Iterates over a sequence of items

```python
# Python for loop iterates OVER things
for item in [1, 2, 3, 4, 5]:
    print(item)

# It's NOT counting from 0 to 4
# It's visiting each element in the list
```

**Mental model:**

```
C for loop:
┌──────────────────────────────────────┐
│  i = 0                               │
│  Is i < 5? → Execute body → i++ → ↺  │
└──────────────────────────────────────┘
   A counter that controls repetition

Python for loop:
┌──────────────────────────────────────┐
│  [1, 2, 3, 4, 5]                     │
│   ↓  ↓  ↓  ↓  ↓                      │
│  Take each item, execute body        │
└──────────────────────────────────────┘
   Walking through a collection
```

---

## The range() Function

To count like C, Python uses `range()`:

```python
# range(stop) - 0 to stop-1
for i in range(5):
    print(i)
# Output: 0, 1, 2, 3, 4

# range(start, stop) - start to stop-1
for i in range(1, 6):
    print(i)
# Output: 1, 2, 3, 4, 5

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i)
# Output: 0, 2, 4, 6, 8
```

### C to Python Translation

| C | Python |
|---|--------|
| `for (int i = 0; i < 5; i++)` | `for i in range(5):` |
| `for (int i = 1; i <= 5; i++)` | `for i in range(1, 6):` |
| `for (int i = 0; i < 10; i += 2)` | `for i in range(0, 10, 2):` |
| `for (int i = 10; i > 0; i--)` | `for i in range(10, 0, -1):` |
| `for (int i = 5; i >= 1; i--)` | `for i in range(5, 0, -1):` |

---

## How range() Works Internally

### range() is NOT a List

```python
>>> range(5)
range(0, 5)           # It's a range object, not a list!

>>> type(range(5))
<class 'range'>

>>> list(range(5))    # Convert to list to see values
[0, 1, 2, 3, 4]
```

### range() is Lazy (Memory Efficient)

```python
# This does NOT create a billion integers in memory:
for i in range(1_000_000_000):
    if i >= 3:
        break
    print(i)
# Only generates numbers as needed!
```

**Memory diagram:**

```
C approach (hypothetical):
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, ...]  ← All numbers stored!
            Memory: O(n)

Python range approach:
range(0, 1000000000)
    │
    └── Current: 0    ← Only ONE number at a time
        Next: 1
        Stop: 1000000000
            Memory: O(1)
```

**This is called "lazy evaluation"** — values are computed only when needed.

---

## Iterating Over Collections

### Iterating Over Lists

```python
colors = ["red", "green", "blue"]

for color in colors:
    print(color)
# Output: red, green, blue
```

```
Memory during iteration:

colors ──► [ "red", "green", "blue" ]
               │
               ▼
Iteration 1: color ──► "red"
Iteration 2: color ──► "green"
Iteration 3: color ──► "blue"
```

### Iterating Over Strings

```python
for char in "Hello":
    print(char)
# Output: H, e, l, l, o
```

### Iterating Over Dictionaries

```python
person = {"name": "Alice", "age": 25}

for key in person:
    print(key, person[key])
# Output: name Alice, age 25
```

---

## Getting Index AND Value: enumerate()

### C Style: Manual Index

```c
char *colors[] = {"red", "green", "blue"};
for (int i = 0; i < 3; i++)
{
    printf("%d: %s\n", i, colors[i]);
}
```

### Python Anti-Pattern (C Habit)

```python
# Works but not Pythonic
colors = ["red", "green", "blue"]
for i in range(len(colors)):
    print(i, colors[i])
```

### Pythonic Way: enumerate()

```python
colors = ["red", "green", "blue"]
for i, color in enumerate(colors):
    print(i, color)
# Output: 0 red, 1 green, 2 blue
```

**How enumerate() works:**

```python
>>> list(enumerate(["a", "b", "c"]))
[(0, 'a'), (1, 'b'), (2, 'c')]    # Returns (index, value) pairs

>>> for i, val in enumerate(["a", "b", "c"]):
...     print(f"Index {i} has value {val}")
Index 0 has value a
Index 1 has value b
Index 2 has value c
```

---

## While Loop (Same as C, Different Syntax)

### C while Loop

```c
int i = 0;
while (i < 5)
{
    printf("%d\n", i);
    i++;
}
```

### Python while Loop

```python
i = 0
while i < 5:
    print(i)
    i += 1  # No i++ in Python!
```

**Key differences:**
- No parentheses around condition
- Colon `:` + indentation (like `if`)
- `i += 1` instead of `i++`

---

## Why There's No i++ or i--

### C Increment/Decrement

```c
i++;    // Post-increment
++i;    // Pre-increment
i--;    // Post-decrement
--i;    // Pre-decrement
```

### Python: Just Use += and -=

```python
i += 1  # Equivalent to i = i + 1
i -= 1  # Equivalent to i = i - 1
```

### Why Python Removed ++/--

1. **Clarity over cleverness:**
   ```c
   // C: What does this do?
   a = b++ + ++c;  // Confusing!
   ```
   
   ```python
   # Python: Always clear
   b += 1
   c += 1
   a = b + c
   ```

2. **Avoids subtle bugs:**
   ```c
   // C bug: 
   if (x = 5)  // Assignment, not comparison! Always true.
   
   // Python: This is a syntax error
   if x = 5:  # SyntaxError!
   ```

3. **Integers are immutable in Python:**
   ```python
   x = 5
   # x++ would mean "modify x in place"
   # But integers can't be modified in place!
   # x += 1 creates a NEW integer object
   ```

**Memory diagram:**

```
x = 5
x ──────► [ int: 5 ]

x += 1  (NOT modifying the 5, creating new object)
x ──────► [ int: 6 ]
          [ int: 5 ]  ← garbage collected
```

---

## break and continue (Same as C)

### break: Exit Loop Early

```python
for i in range(10):
    if i == 5:
        break     # Exit loop immediately
    print(i)
# Output: 0, 1, 2, 3, 4
```

### continue: Skip to Next Iteration

```python
for i in range(5):
    if i == 2:
        continue  # Skip rest of this iteration
    print(i)
# Output: 0, 1, 3, 4  (2 is skipped)
```

**Flow diagram:**

```
for i in range(5):        break at i==2:
    ┌───────────┐         ┌───────────┐
    │ i = 0     │ print   │ i = 0     │ print
    │ i = 1     │ print   │ i = 1     │ print
    │ i = 2     │ print   │ i = 2     │ EXIT ──► out of loop
    │ i = 3     │ print   └───────────┘
    │ i = 4     │ print
    └───────────┘

continue at i==2:
    ┌───────────┐
    │ i = 0     │ print
    │ i = 1     │ print
    │ i = 2     │ SKIP ──┐
    │ i = 3     │ print ◄┘
    │ i = 4     │ print
    └───────────┘
```

---

## else Clause on Loops (Python Only!)

### for/else

```python
for i in range(5):
    if i == 10:
        break
else:
    print("Loop completed without break")
# Output: Loop completed without break

for i in range(5):
    if i == 3:
        break
else:
    print("Loop completed without break")
# Output: (nothing - break was triggered)
```

**When is else executed?** Only if the loop completes normally (no `break`).

**Use case:** Searching for something:

```python
# Check if a number is prime
n = 17
for i in range(2, n):
    if n % i == 0:
        print(f"{n} is not prime")
        break
else:
    print(f"{n} is prime")
# Output: 17 is prime
```

---

## Nested Loops

### C Style

```c
for (int i = 0; i < 3; i++)
{
    for (int j = 0; j < 3; j++)
    {
        printf("(%d, %d) ", i, j);
    }
    printf("\n");
}
```

### Python Style

```python
for i in range(3):
    for j in range(3):
        print(f"({i}, {j})", end=" ")
    print()  # New line
```

**Indentation shows nesting:**

```
for i in range(3):
│   for j in range(3):
│   │   print(...)      ← 8 spaces (inside both loops)
│   print()             ← 4 spaces (inside outer loop only)
```

---

## No do-while in Python

### C: do-while

```c
int i = 0;
do {
    printf("%d\n", i);
    i++;
} while (i < 5);
```

### Python: Simulate with while True + break

```python
i = 0
while True:
    print(i)
    i += 1
    if i >= 5:
        break
```

Or restructure the logic:

```python
i = 0
print(i)  # Do at least once
i += 1
while i < 5:
    print(i)
    i += 1
```

---

## Iterating Multiple Lists: zip()

### C Style: Index Both

```c
int nums[] = {1, 2, 3};
char *names[] = {"one", "two", "three"};
for (int i = 0; i < 3; i++)
{
    printf("%d: %s\n", nums[i], names[i]);
}
```

### Python Style: zip()

```python
nums = [1, 2, 3]
names = ["one", "two", "three"]

for num, name in zip(nums, names):
    print(f"{num}: {name}")
# Output: 1: one, 2: two, 3: three
```

**How zip() works:**

```python
>>> list(zip([1, 2, 3], ["a", "b", "c"]))
[(1, 'a'), (2, 'b'), (3, 'c')]
```

```
[1, 2, 3]       ["a", "b", "c"]
   │                  │
   └─────┬────────────┘
         ▼
zip ──► [(1, 'a'), (2, 'b'), (3, 'c')]
```

---

## Loop Performance Note

### Creating Lists with Loops

```python
# Method 1: Loop and append
squares = []
for i in range(10):
    squares.append(i ** 2)

# Method 2: List comprehension (more Pythonic, faster)
squares = [i ** 2 for i in range(10)]
```

You'll learn list comprehensions later, but know they exist for efficiency.

---

## REPL Experiments

```python
# Basic for loop
>>> for i in range(3):
...     print(i)
0
1
2

# range is lazy
>>> r = range(5)
>>> r
range(0, 5)
>>> list(r)
[0, 1, 2, 3, 4]

# Iterate over string
>>> for c in "Hi":
...     print(c)
H
i

# enumerate
>>> for i, c in enumerate("abc"):
...     print(i, c)
0 a
1 b
2 c

# while loop
>>> i = 0
>>> while i < 3:
...     print(i)
...     i += 1
0
1
2

# break
>>> for i in range(10):
...     if i == 3:
...         break
...     print(i)
0
1
2

# for/else
>>> for i in range(3):
...     pass
... else:
...     print("completed")
completed

# No i++ in Python
>>> i = 5
>>> i++
SyntaxError: invalid syntax
>>> i += 1
>>> i
6
```

---

## Common Mistakes from C Programmers

### Mistake 1: Using C-style for Loop Syntax

```python
# WRONG
for (int i = 0; i < 5; i++):
    print(i)

# RIGHT
for i in range(5):
    print(i)
```

### Mistake 2: Using i++

```python
# WRONG
i++

# RIGHT
i += 1
```

### Mistake 3: Modifying List While Iterating

```python
# WRONG (dangerous)
nums = [1, 2, 3, 4, 5]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)  # Modifying while iterating!

# RIGHT (iterate over copy or use list comprehension)
nums = [1, 2, 3, 4, 5]
nums = [n for n in nums if n % 2 != 0]
```

### Mistake 4: Using range(len()) When Not Needed

```python
# Works but not Pythonic
for i in range(len(items)):
    print(items[i])

# Pythonic
for item in items:
    print(item)

# If you need index too, use enumerate
for i, item in enumerate(items):
    print(i, item)
```

---

## Summary

| Aspect | C | Python |
|--------|---|--------|
| For loop | `for (init; cond; incr)` | `for item in iterable:` |
| Counting loop | `for (i=0; i<n; i++)` | `for i in range(n):` |
| Increment | `i++` or `++i` | `i += 1` |
| Decrement | `i--` or `--i` | `i -= 1` |
| While loop | `while (cond) { }` | `while cond:` |
| Do-while | `do { } while (cond);` | `while True:` + `break` |
| Break/continue | Same | Same |
| else on loop | Not available | Available |
| Iterate collection | Manual index | `for item in collection:` |
| Index + value | Manual | `enumerate()` |

**Key insight:** Python's `for` loop is fundamentally different—it iterates over things, rather than counting. Use `range()` when you need to count.
