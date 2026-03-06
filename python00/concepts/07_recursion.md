# Recursion: Same Logic, Different Syntax

## What You Know (C)

### Classic Factorial Example

```c
#include <stdio.h>

int factorial(int n)
{
    if (n <= 1)        // Base case
        return 1;
    return n * factorial(n - 1);  // Recursive case
}

int main(void)
{
    printf("%d\n", factorial(5));  // 120
    return 0;
}
```

**Recursion concepts (same in any language):**
- **Base case:** When to stop (prevents infinite recursion)
- **Recursive case:** Calling the function with a "smaller" problem
- **Stack:** Each call creates a new stack frame

---

## Python Way

```python
def factorial(n):
    if n <= 1:        # Base case
        return 1
    return n * factorial(n - 1)  # Recursive case

print(factorial(5))  # 120
```

**Differences:**
- `def` instead of return type
- Colon `:` instead of braces
- Indentation defines the body
- No semicolons

**The logic is identical!** If you understand recursion in C, you understand it in Python.

---

## The Call Stack Visualized

Let's trace `factorial(5)`:

### Step-by-Step Execution

```
factorial(5) called
│
└── Is 5 <= 1? No
    Return 5 * factorial(4)
                    │
                    └── Is 4 <= 1? No
                        Return 4 * factorial(3)
                                        │
                                        └── Is 3 <= 1? No
                                            Return 3 * factorial(2)
                                                            │
                                                            └── Is 2 <= 1? No
                                                                Return 2 * factorial(1)
                                                                                │
                                                                                └── Is 1 <= 1? YES!
                                                                                    Return 1 (Base case!)
```

### Stack Frames (Memory Diagram)

```
CALL PHASE (building the stack):
┌───────────────────────────────────────────────────┐
│                                                   │
│  ┌─────────────────────────────────────────────┐  │
│  │  factorial(1)  n=1                          │  │  ← Top of stack
│  │  Returns: 1 (base case)                     │  │
│  ├─────────────────────────────────────────────┤  │
│  │  factorial(2)  n=2                          │  │
│  │  Waiting for: factorial(1)                  │  │
│  ├─────────────────────────────────────────────┤  │
│  │  factorial(3)  n=3                          │  │
│  │  Waiting for: factorial(2)                  │  │
│  ├─────────────────────────────────────────────┤  │
│  │  factorial(4)  n=4                          │  │
│  │  Waiting for: factorial(3)                  │  │
│  ├─────────────────────────────────────────────┤  │
│  │  factorial(5)  n=5                          │  │
│  │  Waiting for: factorial(4)                  │  │
│  └─────────────────────────────────────────────┘  │
│                                                   │
│  Stack grows DOWNWARD (more calls = more frames)  │
└───────────────────────────────────────────────────┘

RETURN PHASE (unwinding the stack):

factorial(1) returns 1
       ↓
factorial(2) returns 2 * 1 = 2
       ↓
factorial(3) returns 3 * 2 = 6
       ↓
factorial(4) returns 4 * 6 = 24
       ↓
factorial(5) returns 5 * 24 = 120
       ↓
     Result: 120
```

---

## Python's Recursion Limit

### C: Stack Overflow (Crash)

```c
void infinite(void)
{
    infinite();  // Eventually: Segmentation fault
}
```

### Python: RecursionError (Controlled Failure)

```python
def infinite():
    return infinite()

infinite()
# RecursionError: maximum recursion depth exceeded
```

**Python has a default limit of ~1000 recursive calls:**

```python
>>> import sys
>>> sys.getrecursionlimit()
1000

# You can change it (but be careful!)
>>> sys.setrecursionlimit(2000)
```

**Why the limit?** To prevent actual stack overflow and protect you from infinite recursion bugs.

---

## Base Case: The Critical Component

### What Happens Without a Base Case?

```python
def broken_factorial(n):
    return n * broken_factorial(n - 1)  # No base case!

broken_factorial(5)
# broken_factorial(5)
# broken_factorial(4)
# broken_factorial(3)
# ...
# broken_factorial(-997)
# RecursionError: maximum recursion depth exceeded
```

**Stack diagram for infinite recursion:**

```
┌─────────────────┐
│ broken(-997)    │  ← 1000th call (limit reached!)
├─────────────────┤
│ broken(-996)    │
├─────────────────┤
│      ...        │
├─────────────────┤
│ broken(1)       │
├─────────────────┤
│ broken(2)       │
├─────────────────┤
│      ...        │
├─────────────────┤
│ broken(5)       │  ← Original call
└─────────────────┘
         │
         ▼
   RecursionError!
```

### Proper Base Case

```python
def factorial(n):
    if n <= 1:        # BASE CASE: stop condition
        return 1
    return n * factorial(n - 1)
```

**Always ask: "When does this stop?"**

---

## Common Recursive Patterns

### Pattern 1: Countdown

```python
def countdown(n):
    if n <= 0:           # Base case
        print("Done!")
        return
    print(n)
    countdown(n - 1)     # Recursive case

countdown(5)
# Output: 5, 4, 3, 2, 1, Done!
```

### Pattern 2: Sum of Numbers 1 to N

```python
def sum_to_n(n):
    if n <= 0:           # Base case
        return 0
    return n + sum_to_n(n - 1)  # Recursive case

print(sum_to_n(5))  # 15 (5+4+3+2+1)
```

**Stack trace for sum_to_n(5):**

```
sum_to_n(5) = 5 + sum_to_n(4)
                  │
                  └── sum_to_n(4) = 4 + sum_to_n(3)
                                        │
                                        └── sum_to_n(3) = 3 + sum_to_n(2)
                                                              │
                                                              └── sum_to_n(2) = 2 + sum_to_n(1)
                                                                                    │
                                                                                    └── sum_to_n(1) = 1 + sum_to_n(0)
                                                                                                          │
                                                                                                          └── sum_to_n(0) = 0

Unwinding:
sum_to_n(0) = 0
sum_to_n(1) = 1 + 0 = 1
sum_to_n(2) = 2 + 1 = 3
sum_to_n(3) = 3 + 3 = 6
sum_to_n(4) = 4 + 6 = 10
sum_to_n(5) = 5 + 10 = 15
```

### Pattern 3: Fibonacci

```python
def fibonacci(n):
    if n <= 1:           # Base cases
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)  # Two recursive calls!

print(fibonacci(6))  # 8
```

**Fibonacci creates a tree of calls (inefficient!):**

```
                    fib(5)
                   /      \
              fib(4)      fib(3)
             /    \       /    \
         fib(3)  fib(2) fib(2) fib(1)
         /   \    /  \    /  \
     fib(2) fib(1) fib(1) fib(0) fib(1) fib(0)
     /   \
fib(1) fib(0)
```

**Note:** This tree grows exponentially! That's why naive recursive Fibonacci is slow.

---

## Iteration vs Recursion

### The Same Problem Solved Two Ways

**Factorial with Iteration (loop):**
```python
def factorial_iterative(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
```

**Factorial with Recursion:**
```python
def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)
```

**Both give the same answer!**

### When to Use Which?

| Use Iteration When | Use Recursion When |
|-------------------|-------------------|
| Simple counting/accumulation | Problem naturally breaks into subproblems |
| Performance is critical | Tree/graph traversal |
| Deep recursion possible | Mathematical definitions (factorial, Fibonacci) |
| Memory is limited | Code clarity matters more than speed |

### Memory Comparison

**Iterative factorial(1000):**
```
Memory: O(1) - just one variable 'result'
```

**Recursive factorial(1000):**
```
Memory: O(n) - 1000 stack frames!
(Would hit RecursionError in Python)
```

---

## Local Variables in Recursive Calls

Each recursive call has its own local variables:

```python
def countdown(n):
    print(f"Entering with n={n}")
    if n <= 0:
        return
    countdown(n - 1)
    print(f"Returning from n={n}")

countdown(3)
```

**Output:**
```
Entering with n=3
Entering with n=2
Entering with n=1
Entering with n=0
Returning from n=1
Returning from n=2
Returning from n=3
```

**Stack frames with local variables:**

```
┌─────────────────────┐
│ countdown(0)        │  n=0 (local to THIS call)
│ Returns immediately │
├─────────────────────┤
│ countdown(1)        │  n=1 (local to THIS call)
│ Waiting...          │
├─────────────────────┤
│ countdown(2)        │  n=2 (local to THIS call)
│ Waiting...          │
├─────────────────────┤
│ countdown(3)        │  n=3 (local to THIS call)
│ Waiting...          │
└─────────────────────┘

Each 'n' is separate! Changing one doesn't affect others.
```

---

## Recursion with Multiple Parameters

```python
def power(base, exponent):
    if exponent == 0:           # Base case
        return 1
    return base * power(base, exponent - 1)  # Recursive case

print(power(2, 3))  # 8 (2 * 2 * 2)
```

**Trace:**
```
power(2, 3) = 2 * power(2, 2)
                  │
                  └── power(2, 2) = 2 * power(2, 1)
                                        │
                                        └── power(2, 1) = 2 * power(2, 0)
                                                              │
                                                              └── power(2, 0) = 1

Unwinding:
power(2, 0) = 1
power(2, 1) = 2 * 1 = 2
power(2, 2) = 2 * 2 = 4
power(2, 3) = 2 * 4 = 8
```

---

## Tail Recursion (Advanced Note)

### What is Tail Recursion?

When the recursive call is the **last thing** the function does:

```python
# NOT tail recursive (does multiplication AFTER call)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)  # Must wait for call, then multiply

# Tail recursive (call is the last operation)
def factorial_tail(n, accumulator=1):
    if n <= 1:
        return accumulator
    return factorial_tail(n - 1, n * accumulator)  # Just the call, nothing after
```

### Why Does It Matter?

In some languages (not Python!), tail recursion can be optimized to use constant memory (like a loop). Python does **not** optimize tail recursion, so both versions use O(n) stack space.

---

## REPL Experiments

```python
# Simple recursion
>>> def factorial(n):
...     if n <= 1:
...         return 1
...     return n * factorial(n - 1)
...
>>> factorial(5)
120

# Check recursion limit
>>> import sys
>>> sys.getrecursionlimit()
1000

# See RecursionError
>>> def infinite():
...     return infinite()
...
>>> infinite()
RecursionError: maximum recursion depth exceeded

# Countdown to see call order
>>> def countdown(n):
...     if n <= 0:
...         print("Done!")
...         return
...     print(n)
...     countdown(n - 1)
...
>>> countdown(3)
3
2
1
Done!

# With return values
>>> def sum_to_n(n):
...     if n <= 0:
...         return 0
...     return n + sum_to_n(n - 1)
...
>>> sum_to_n(5)
15
```

---

## Common Mistakes

### Mistake 1: Forgetting the Base Case

```python
# WRONG - infinite recursion
def broken(n):
    return n + broken(n - 1)

# RIGHT - has base case
def fixed(n):
    if n <= 0:
        return 0
    return n + fixed(n - 1)
```

### Mistake 2: Base Case Never Reached

```python
# WRONG - base case will never be hit for negative numbers
def countdown(n):
    if n == 0:      # Only stops at exactly 0
        return
    countdown(n - 1)

countdown(-5)  # Never reaches 0! RecursionError!

# RIGHT - handle edge cases
def countdown(n):
    if n <= 0:      # Stops at 0 OR below
        return
    countdown(n - 1)
```

### Mistake 3: Not Returning Recursive Result

```python
# WRONG - forgot to return
def factorial(n):
    if n <= 1:
        return 1
    factorial(n - 1)  # Missing 'return'!

print(factorial(5))  # None!

# RIGHT
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)  # Return the result!
```

---

## Comparison: C vs Python Recursion

| Aspect | C | Python |
|--------|---|--------|
| Syntax | `type func(params) { }` | `def func(params):` |
| Stack overflow | Segfault (crash) | RecursionError (exception) |
| Recursion limit | OS stack size | ~1000 (configurable) |
| Tail optimization | Compiler dependent | Not optimized |
| Debug difficulty | Hard (gdb) | Easier (traceback) |

**The algorithm is the same.** Only syntax and error handling differ.

---

## When to Use Recursion in Python

✅ **Good uses:**
- Tree/graph traversal
- Parsing nested structures (JSON, XML)
- Mathematical computations (when depth is limited)
- Divide-and-conquer algorithms
- When code clarity matters more than performance

❌ **Avoid when:**
- Deep recursion possible (use iteration instead)
- Performance critical (iteration is faster)
- Simple counting problems (use loops)

---

## Summary

```
┌──────────────────────────────────────────────────────────────┐
│                     RECURSION TEMPLATE                       │
├──────────────────────────────────────────────────────────────┤
│  def recursive_function(parameters):                         │
│      if BASE_CONDITION:          # When to stop              │
│          return BASE_VALUE       # What to return            │
│      return COMBINE(             # How to combine            │
│          recursive_function(SMALLER_PROBLEM)                 │
│      )                                                       │
└──────────────────────────────────────────────────────────────┘

Key Questions:
1. What is the base case? (When do I stop?)
2. What do I return in the base case?
3. How do I make the problem smaller?
4. How do I combine the recursive result?
```
