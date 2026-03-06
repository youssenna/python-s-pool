# C to Python Cheatsheet

## Quick Reference for 42 Students

---

## Basics

| C | Python | Notes |
|---|--------|-------|
| `#include <stdio.h>` | (nothing) | `print()` is built-in |
| `int main(void) { }` | (nothing) | Code runs top to bottom |
| `return 0;` | (nothing) | No exit code needed |
| `;` | (nothing) | No semicolons |
| `{ }` | `:` + indent | Indentation defines blocks |
| `// comment` | `# comment` | Single-line comment |
| `/* multi */` | `""" multi """` | Multi-line (or triple quotes) |

---

## Variables and Types

| C | Python | Notes |
|---|--------|-------|
| `int x = 42;` | `x = 42` | No type declaration |
| `float f = 3.14;` | `f = 3.14` | Type is inferred |
| `char c = 'A';` | `c = 'A'` | It's a string of length 1 |
| `char *s = "hi";` | `s = "hi"` | Strings are objects |
| `const int X = 10;` | `X = 10` | Convention: UPPER_CASE |
| `NULL` | `None` | Python's "nothing" value |

---

## Output

| C | Python | Output |
|---|--------|--------|
| `printf("Hello\n");` | `print("Hello")` | `Hello` |
| `printf("%d", 42);` | `print(42)` | `42` |
| `printf("%d %d", 1, 2);` | `print(1, 2)` | `1 2` |
| `printf("x=%d", x);` | `print(f"x={x}")` | `x=5` |
| `printf("%.2f", 3.14159);` | `print(f"{3.14159:.2f}")` | `3.14` |

---

## Input

| C | Python | Notes |
|---|--------|-------|
| `scanf("%d", &x);` | `x = int(input())` | Always convert! |
| `scanf("%s", str);` | `s = input()` | No buffer overflow |
| `scanf("%f", &f);` | `f = float(input())` | Explicit conversion |

---

## Operators

| C | Python | Notes |
|---|--------|-------|
| `+  -  *` | `+  -  *` | Same |
| `/` | `//` | Integer division |
| `/` | `/` | True division (returns float) |
| `%` | `%` | Modulo |
| `++i` / `i++` | `i += 1` | No `++` in Python |
| `--i` / `i--` | `i -= 1` | No `--` in Python |
| `**` (none) | `**` | Exponentiation: `2**3 = 8` |

---

## Comparison

| C | Python | Notes |
|---|--------|-------|
| `==  !=` | `==  !=` | Same |
| `<  >  <=  >=` | `<  >  <=  >=` | Same |
| `&&` | `and` | Logical AND |
| `\|\|` | `or` | Logical OR |
| `!` | `not` | Logical NOT |

**Python bonus:** Chained comparisons work correctly!
```python
1 < x < 10    # True if x is between 1 and 10
```

---

## Conditionals

**C:**
```c
if (x > 5) {
    printf("big");
} else if (x > 0) {
    printf("small");
} else {
    printf("zero or negative");
}
```

**Python:**
```python
if x > 5:
    print("big")
elif x > 0:
    print("small")
else:
    print("zero or negative")
```

**Ternary:**
```c
// C:
result = (x > 5) ? "big" : "small";
```
```python
# Python:
result = "big" if x > 5 else "small"
```

---

## Loops

### For Loop

**C:**
```c
for (int i = 0; i < 5; i++) {
    printf("%d\n", i);
}
```

**Python:**
```python
for i in range(5):
    print(i)
```

| C | Python |
|---|--------|
| `for (i=0; i<5; i++)` | `for i in range(5):` |
| `for (i=1; i<=5; i++)` | `for i in range(1, 6):` |
| `for (i=0; i<10; i+=2)` | `for i in range(0, 10, 2):` |
| `for (i=5; i>=0; i--)` | `for i in range(5, -1, -1):` |

### While Loop

**C:**
```c
while (x > 0) {
    printf("%d\n", x);
    x--;
}
```

**Python:**
```python
while x > 0:
    print(x)
    x -= 1
```

---

## Functions

**C:**
```c
int add(int a, int b) {
    return a + b;
}

void greet(char *name) {
    printf("Hello, %s!\n", name);
}
```

**Python:**
```python
def add(a, b):
    return a + b

def greet(name):
    print(f"Hello, {name}!")
```

**With type annotations (optional):**
```python
def add(a: int, b: int) -> int:
    return a + b

def greet(name: str) -> None:
    print(f"Hello, {name}!")
```

---

## Strings

| C | Python | Notes |
|---|--------|-------|
| `char s[] = "hi";` | `s = "hi"` | String object |
| `strlen(s)` | `len(s)` | Length |
| `s[0]` | `s[0]` | Access character |
| `s[0] = 'H';` | ❌ Error! | Strings immutable |
| `strcmp(a, b) == 0` | `a == b` | Direct comparison |
| `strcat(a, b)` | `a + b` | Concatenation |

**Python extras:**
```python
s[-1]           # Last character
s[1:4]          # Slice: characters 1-3
s[::-1]         # Reverse string
s.upper()       # "HELLO"
s.lower()       # "hello"
s.split(",")    # Split into list
",".join(lst)   # Join list into string
```

---

## Arrays / Lists

**C:**
```c
int arr[5] = {1, 2, 3, 4, 5};
int len = 5;  // Must track manually
arr[0] = 10;
```

**Python:**
```python
arr = [1, 2, 3, 4, 5]
len(arr)         # 5 (built-in)
arr[0] = 10      # Mutable!
arr.append(6)    # Add to end
arr.pop()        # Remove from end
```

---

## Memory Model

| C | Python |
|---|--------|
| Variable IS memory | Variable POINTS to object |
| Fixed types | Dynamic types |
| malloc/free | Automatic garbage collection |
| Pointers | References (automatic) |
| Stack/heap manual | Managed automatically |

---

## Common Patterns

### Iterate with Index

**C:**
```c
for (int i = 0; i < len; i++) {
    printf("%d: %s\n", i, arr[i]);
}
```

**Python:**
```python
for i, item in enumerate(arr):
    print(f"{i}: {item}")
```

### Read Until Condition

**C:**
```c
int n;
while (scanf("%d", &n) == 1) {
    // process n
}
```

**Python:**
```python
while True:
    line = input()
    if not line:
        break
    n = int(line)
    # process n
```

### Swap Variables

**C:**
```c
int temp = a;
a = b;
b = temp;
```

**Python:**
```python
a, b = b, a
```

---

## Error Handling

| C | Python |
|---|--------|
| Return codes | Exceptions |
| `if (ptr == NULL)` | `if x is None:` |
| Segfault | Traceback with line numbers |
| Undefined behavior | Clear error messages |

---

## Running Code

| C | Python |
|---|--------|
| `gcc file.c -o prog` | (nothing) |
| `./prog` | `python3 file.py` |
| Compile then run | Interpret directly |

---

## Quick Fixes for C Habits

| C Habit | Python Fix |
|---------|------------|
| Adding `;` | Remove them |
| Using `{}` | Use `:` and indentation |
| Using `&&` `\|\|` `!` | Use `and` `or` `not` |
| Using `i++` | Use `i += 1` |
| Using `printf("%d", x)` | Use `print(x)` or `print(f"{x}")` |
| Using `scanf("%d", &x)` | Use `x = int(input())` |
| Comparing strings with `==` | Still use `==` (it works!) |
| Declaring types | Just assign values |
| Writing `main()` | Just write code at top level |

---

## Python Zen (Philosophy)

```python
>>> import this
```

Key principles:
- **Explicit is better than implicit** (`int(x)` not auto-convert)
- **Readability counts** (clean syntax)
- **Simple is better than complex** (no `malloc`)
- **Errors should never pass silently** (exceptions, not segfaults)

---

## File Structure

| C Project | Python Project |
|-----------|----------------|
| `main.c` | `main.py` |
| `*.h` headers | No headers needed |
| `Makefile` | (optional) `requirements.txt` |
| Compile to binary | Run directly |

---

## Summary: The Big Shifts

1. **No types** — Python figures them out
2. **No braces** — Indentation IS the syntax
3. **No semicolons** — Just newlines
4. **No pointers** — References are automatic
5. **No malloc/free** — Garbage collection handles it
6. **No main()** — Code runs top to bottom
7. **No compilation** — Run directly with `python3`
