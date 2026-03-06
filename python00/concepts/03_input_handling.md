# input() vs scanf(): Getting User Input

## What You Know (C)

```c
#include <stdio.h>

int main(void)
{
    int age;
    char name[50];
    float height;
    
    printf("Enter your age: ");
    scanf("%d", &age);           // Need format specifier AND pointer
    
    printf("Enter your name: ");
    scanf("%s", name);           // Buffer overflow risk!
    
    printf("Enter your height: ");
    scanf("%f", &height);
    
    printf("Name: %s, Age: %d, Height: %.2f\n", name, age, height);
    return 0;
}
```

**C pain points:**
- Must use correct format specifier (`%d`, `%s`, `%f`)
- Must pass pointer (`&age`) for non-arrays
- Buffer overflow if input too long
- No newline handling confusion
- Return value often ignored (risky!)
- Must include `<stdio.h>`

---

## Python Way

```python
name = input("Enter your name: ")
age = input("Enter your age: ")
height = input("Enter your height: ")

print(f"Name: {name}, Age: {age}, Height: {height}")
```

**Wait! There's a catch...**

```python
>>> age = input("Enter your age: ")
Enter your age: 25
>>> age
'25'           # It's a STRING, not an integer!
>>> type(age)
<class 'str'>
```

**`input()` ALWAYS returns a string.** You must convert it yourself.

---

## How input() Works Internally

```
┌────────────────────────────────────────────────────────────────┐
│                        input(prompt)                           │
├────────────────────────────────────────────────────────────────┤
│  1. Print the prompt to stdout (without newline)               │
│  2. Wait for user to type something and press Enter            │
│  3. Read the entire line from stdin                            │
│  4. Strip the trailing newline                                 │
│  5. Return as a STRING                                         │
└────────────────────────────────────────────────────────────────┘

User types: 42<Enter>

                    ┌─────────────────┐
input("Age: ") ────► │ str object: "42" │
                    └─────────────────┘
                           │
                           ▼
            NOT an int! It's the STRING "42"
```

---

## Type Conversion: str to int/float

### The `int()` Function

```python
>>> age_str = "25"
>>> age = int(age_str)
>>> age
25
>>> type(age)
<class 'int'>
```

**Memory transformation:**

```
age_str ──────► [ str object: "25" ]
                        │
                    int("25")
                        │
                        ▼
age ──────────► [ int object: 25 ]
```

### The `float()` Function

```python
>>> height_str = "1.75"
>>> height = float(height_str)
>>> height
1.75
>>> type(height)
<class 'float'>
```

### Combining input() and int()

```python
# Two steps (clear)
age_str = input("Enter age: ")
age = int(age_str)

# One step (common pattern)
age = int(input("Enter age: "))
```

**How the one-liner works:**

```
                                      User types "25"
                                            │
                                            ▼
age = int(input("Enter age: "))
              │
              └─► Returns "25" (str)
         │
         └─────► int("25") → 25 (int)
    │
    └───────────► age now refers to int 25
```

---

## Why Python Doesn't Auto-Convert (Design Philosophy)

### C's Approach: Implicit, Dangerous

```c
int x;
scanf("%d", &x);  // Implicitly expects integer, fails silently on "hello"
```

### Python's Approach: Explicit, Safe

```python
x_str = input()    # Always string — you KNOW what you have
x = int(x_str)     # YOU decide to convert — explicit is better than implicit
```

**Python Zen:** "Explicit is better than implicit."

---

## What Happens When Conversion Fails?

### C Behavior

```c
int x;
printf("Enter number: ");
scanf("%d", &x);
// User types "hello"
// x contains garbage or 0, no error!
```

### Python Behavior

```python
>>> x = int("hello")
ValueError: invalid literal for int() with base 10: 'hello'
```

**Python crashes loudly!** This is better because:
1. You know something went wrong
2. You can fix it
3. No silent garbage data

---

## No Buffer Overflow!

### C Vulnerability

```c
char name[10];
printf("Name: ");
scanf("%s", name);
// User types: "AAAAAAAAAAAAAAAAAAAAAAAAAA"
// BUFFER OVERFLOW! Memory corruption, potential exploit!
```

### Python Safety

```python
name = input("Name: ")
# User types: "AAAAAAAAAAAAAAAAAAAAAAAAAA"
# No problem! Python handles any length
```

**Memory diagram showing why:**

```
C (fixed buffer):
name: [ A | A | A | A | A | A | A | A | A | A ] ← only 10 bytes!
                                              ↓
Extra input overwrites adjacent memory ──────► CRASH or EXPLOIT

Python (dynamic):
name ──► [ str object: "AAAAAAAAAAAAAAAAAAAAAAAAAA" ]
          Python allocates exactly as much memory as needed.
          No overflow possible!
```

---

## No Pointer Required!

### C: Must Pass Pointer

```c
int x;
scanf("%d", &x);    // &x gives address of x
```

**Why?** `scanf` needs to WRITE to your variable. In C, to modify a variable inside a function, you pass its address.

### Python: Just Assignment

```python
x = int(input())
```

**Why no pointer?** Python's `input()` RETURNS a value. You don't pass a variable to be modified — you receive a new object and assign it to a name.

```
C Model:
┌──────────┐         ┌──────────┐
│ &x ──────────────► │ x        │
└──────────┘         │ (empty)  │
      │              └──────────┘
      │ scanf writes to this address
      ▼
┌──────────┐
│ x = 42   │
└──────────┘

Python Model:
                    ┌─────────────────┐
input() ──────────► │ str object: "42" │
                    └─────────────────┘
                            │
            x = int(...)    │
                            ▼
x ─────────────────► [ int object: 42 ]
```

---

## Handling Different Types

### Reading an Integer

```python
num = int(input("Enter a number: "))
```

### Reading a Float

```python
price = float(input("Enter price: "))
```

### Reading Multiple Values on One Line

```python
# User enters: 10 20 30
line = input("Enter three numbers: ")
parts = line.split()  # Split by whitespace → ["10", "20", "30"]

a = int(parts[0])  # 10
b = int(parts[1])  # 20
c = int(parts[2])  # 30

# Or more elegantly:
a, b, c = map(int, input("Enter three numbers: ").split())
```

---

## The Newline Situation

### C scanf() Newline Issue

```c
int x;
char c;
scanf("%d", &x);    // Reads number, leaves \n in buffer
scanf("%c", &c);    // Reads the \n, not user input!
```

This causes countless bugs in C.

### Python input() Handles It

```python
x = int(input("Number: "))
c = input("Character: ")    # Works perfectly!
```

**Why?** `input()` reads the ENTIRE line including the newline, then STRIPS the newline before returning. Clean and predictable.

---

## Arithmetic with Input

### The Classic Mistake

```python
>>> a = input("First number: ")
First number: 5
>>> b = input("Second number: ")
Second number: 3
>>> a + b
'53'        # STRING concatenation, not addition!
```

```
Memory Diagram:

a ──────► [ str: "5" ]
b ──────► [ str: "3" ]

"5" + "3" = "53"   ← String concatenation!
```

### The Correct Way

```python
>>> a = int(input("First number: "))
First number: 5
>>> b = int(input("Second number: "))
Second number: 3
>>> a + b
8           # Integer addition!
```

```
Memory Diagram:

a ──────► [ int: 5 ]
b ──────► [ int: 3 ]

5 + 3 = 8   ← Integer addition!
```

---

## Comparison: scanf() vs input()

| Aspect | C `scanf()` | Python `input()` |
|--------|-------------|------------------|
| Import | `#include <stdio.h>` | None (built-in) |
| Format specifier | Required (`%d`, `%s`) | Not needed |
| Return type | Varies with specifier | Always `str` |
| Type conversion | Automatic (risky) | Manual (safe) |
| Pointer needed | Yes (`&var`) | No |
| Buffer overflow | Possible | Impossible |
| Invalid input | Silent failure | Exception raised |
| Newline handling | Tricky | Automatic |
| Multiple values | One `scanf()` call | Split manually |

---

## REPL Experiments

```python
# Basic input
>>> name = input("Name: ")
Name: Alice
>>> name
'Alice'
>>> type(name)
<class 'str'>

# Number input - the mistake
>>> x = input("Number: ")
Number: 42
>>> x + 10
TypeError: can only concatenate str (not "int") to str

# Number input - correct
>>> x = int(input("Number: "))
Number: 42
>>> x + 10
52

# What happens with bad input?
>>> x = int(input("Number: "))
Number: hello
ValueError: invalid literal for int() with base 10: 'hello'

# Float conversion
>>> x = float(input("Decimal: "))
Decimal: 3.14
>>> x * 2
6.28

# Empty input
>>> x = input("Enter something: ")
Enter something: 
>>> x
''
>>> len(x)
0

# Input with leading/trailing spaces
>>> x = input("Name: ")
Name:    Alice   
>>> x
'   Alice   '          # Spaces preserved!
>>> x.strip()
'Alice'                # .strip() removes them
```

---

## Common Mistakes from C Programmers

### Mistake 1: Forgetting to Convert

```python
# WRONG
age = input("Age: ")
if age > 18:           # TypeError! Can't compare str to int
    print("Adult")

# RIGHT
age = int(input("Age: "))
if age > 18:
    print("Adult")
```

### Mistake 2: Expecting scanf-style Parsing

```python
# C habit - expecting to parse format
x, y = input("%d %d")  # WRONG! This literally prompts with "%d %d"

# Python way
x, y = map(int, input("Enter two numbers: ").split())
```

### Mistake 3: Looking for Pointer Syntax

```python
# There is no & in Python. Period.
# You never need to pass addresses.
# input() RETURNS the value, you don't pass a destination.
```

---

## Summary

```
┌────────────────────────────────────────────────────────────┐
│                     input() Summary                        │
├────────────────────────────────────────────────────────────┤
│  • Always returns a STRING                                 │
│  • Convert with int(), float() as needed                   │
│  • No format specifiers                                    │
│  • No pointers                                             │
│  • No buffer overflow possible                             │
│  • Reads entire line, strips newline                       │
│  • Fails loudly on bad conversion (ValueError)             │
└────────────────────────────────────────────────────────────┘

Basic pattern:
  variable = type(input("prompt: "))

Examples:
  name = input("Name: ")              # Keep as string
  age = int(input("Age: "))           # Convert to int
  price = float(input("Price: "))     # Convert to float
```
