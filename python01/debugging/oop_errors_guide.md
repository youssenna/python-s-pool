# OOP Debugging Guide 🔧

## C Developer's Perspective

In C, you dealt with:
- Segmentation faults (accessing bad memory)
- Null pointer dereferences
- Memory leaks
- Undefined behavior

In Python OOP, you'll encounter different errors, but they're **much more descriptive**!

---

## Error 1: `TypeError: __init__() missing required argument`

### The Error:
```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person()  # Oops! Forgot arguments
```

```
Traceback (most recent call last):
  File "test.py", line 6, in <module>
    p = Person()
TypeError: __init__() missing 2 required positional arguments: 'name' and 'age'
```

### C Equivalent Problem:
```c
struct Person *create_person(char *name, int age);

// Calling without arguments would be a compile error in C
create_person();  // Error at compile time
```

### The Fix:
```python
p = Person("Alice", 30)  # Provide all required arguments
```

### Prevention:
- Use default arguments for optional parameters:
```python
def __init__(self, name, age=0):  # age is optional
```

---

## Error 2: `TypeError: method() takes 1 positional argument but 2 were given`

### The Error:
```python
class Calculator:
    def add(x, y):  # Missing 'self'!
        return x + y

calc = Calculator()
calc.add(1, 2)
```

```
TypeError: add() takes 2 positional arguments but 3 were given
```

### Wait, 3 arguments? I only passed 2!

Python automatically passes `self` as the first argument. So:
- You passed: `1, 2`
- Python added: `calc` (as self)
- Total: `calc, 1, 2` = 3 arguments

### C Equivalent:
```c
// It's like forgetting to accept the 'this' pointer:
void add(int x, int y);  // Wrong - no struct pointer

// Should be:
void add(Calculator *self, int x, int y);  // Correct
```

### The Fix:
```python
class Calculator:
    def add(self, x, y):  # Always include 'self'!
        return x + y
```

---

## Error 3: `AttributeError: 'X' object has no attribute 'y'`

### The Error:
```python
class Dog:
    def __init__(self, name):
        self.nme = name  # Typo: 'nme' instead of 'name'

fido = Dog("Fido")
print(fido.name)  # Looking for 'name', but we set 'nme'
```

```
AttributeError: 'Dog' object has no attribute 'name'
```

### C Equivalent:
```c
struct Dog {
    char *nme;  // Oops, typo
};

struct Dog fido;
fido.name;  // Compile error: no member named 'name'
```

But C catches this at **compile time**, Python catches it at **runtime**!

### Debugging Steps:
```python
>>> fido.__dict__
{'nme': 'Fido'}  # Aha! We see the typo!
```

### Prevention:
- Use type hints and a linter (pylint, mypy)
- Check `__dict__` when debugging

---

## Error 4: Forgetting to Call `super().__init__()`

### The Error:
```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        # Forgot to call super().__init__(name)!
        self.breed = breed

fido = Dog("Fido", "Labrador")
print(fido.name)  # Error!
```

```
AttributeError: 'Dog' object has no attribute 'name'
```

### C Equivalent:
```c
// Like having a base struct but forgetting to initialize it:
struct Animal {
    char *name;
};

struct Dog {
    struct Animal base;  // Need to initialize this!
    char *breed;
};

void init_dog(struct Dog *d, char *name, char *breed) {
    // Forgot: init_animal(&d->base, name);
    d->breed = breed;
}
```

### The Fix:
```python
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # Initialize parent first!
        self.breed = breed
```

### Memory Diagram:
```
WITHOUT super().__init__():          WITH super().__init__():
┌─────────────────────┐              ┌─────────────────────┐
│ Dog instance        │              │ Dog instance        │
│   breed: 'Labrador' │              │   name: 'Fido'      │
│   (no name!)        │              │   breed: 'Labrador' │
└─────────────────────┘              └─────────────────────┘
```

---

## Error 5: Mutable Default Arguments

### The Error (Subtle Bug!):
```python
class ShoppingCart:
    def __init__(self, items=[]):  # DANGER: Mutable default!
        self.items = items

cart1 = ShoppingCart()
cart1.items.append("apple")

cart2 = ShoppingCart()
print(cart2.items)  # Expected: [], Got: ['apple']!
```

### Why This Happens:
The default `[]` is created **once** when the function is defined, not each time it's called!

### Memory Diagram:
```
WHAT YOU EXPECT:                    WHAT ACTUALLY HAPPENS:
cart1.items → [apple]               cart1.items ─┐
cart2.items → []                                 ├→ [apple]  (SAME LIST!)
                                    cart2.items ─┘
```

### C Equivalent:
```c
// Like having a static local variable:
static int* default_items = NULL;  // Shared between all calls!
```

### The Fix:
```python
class ShoppingCart:
    def __init__(self, items=None):  # Use None as default
        self.items = items if items is not None else []
        # Or: self.items = items or []
```

---

## Error 6: `TypeError: 'NoneType' object is not subscriptable`

### The Error:
```python
class DataStore:
    def __init__(self):
        self.data = None  # Not initialized!

    def get_first(self):
        return self.data[0]  # Error if data is None

store = DataStore()
store.get_first()
```

```
TypeError: 'NoneType' object is not subscriptable
```

### C Equivalent:
```c
// Like dereferencing a NULL pointer:
char *data = NULL;
char first = data[0];  // Segfault!
```

### The Fix:
```python
def get_first(self):
    if self.data is None:
        raise ValueError("Data not initialized")
    return self.data[0]

# Or initialize properly:
def __init__(self):
    self.data = []  # Empty list instead of None
```

---

## Error 7: Circular Import with Classes

### The Error:
```python
# file: animal.py
from dog import Dog  # Imports dog.py

class Animal:
    pass

# file: dog.py
from animal import Animal  # Imports animal.py → imports dog.py → ...

class Dog(Animal):
    pass
```

```
ImportError: cannot import name 'Dog' from partially initialized module 'dog'
```

### Solutions:
1. **Import inside the method:**
```python
class Animal:
    def create_dog(self):
        from dog import Dog  # Import when needed
        return Dog()
```

2. **Use TYPE_CHECKING for type hints:**
```python
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dog import Dog  # Only imported for type checking
```

3. **Restructure your code** (best solution)

---

## Error 8: `RecursionError` with `__getattr__`

### The Error:
```python
class Magic:
    def __getattr__(self, name):
        return self.data[name]  # Oops! self.data triggers __getattr__!

m = Magic()
m.something
```

```
RecursionError: maximum recursion depth exceeded
```

### Why:
`self.data` → attribute not found → calls `__getattr__` → `self.data` → ...

### The Fix:
```python
class Magic:
    def __init__(self):
        self.__dict__['data'] = {}  # Bypass __getattr__
    
    def __getattr__(self, name):
        return self.__dict__['data'].get(name)  # Use __dict__ directly
```

---

## Debugging Techniques

### 1. Use `__dict__` to Inspect Object State
```python
>>> obj.__dict__
{'attr1': 'value1', 'attr2': 'value2'}
```

### 2. Use `type()` to Check Object Type
```python
>>> type(obj)
<class '__main__.MyClass'>
```

### 3. Use `isinstance()` for Type Checking
```python
>>> isinstance(obj, MyClass)
True
>>> isinstance(obj, ParentClass)
True  # Also True for parent classes!
```

### 4. Use `dir()` to List All Attributes/Methods
```python
>>> dir(obj)
['__class__', '__init__', 'my_method', 'my_attr', ...]
```

### 5. Use `vars()` (Similar to `__dict__`)
```python
>>> vars(obj)
{'attr1': 'value1'}
```

### 6. Check Method Resolution Order
```python
>>> MyClass.__mro__
(<class 'MyClass'>, <class 'ParentClass'>, <class 'object'>)
```

### 7. Use `hasattr()` Before Accessing
```python
if hasattr(obj, 'data'):
    process(obj.data)
```

---

## Common Gotchas Summary

| Error | Cause | Fix |
|-------|-------|-----|
| Missing self | Forgot `self` in method | Add `self` as first parameter |
| AttributeError | Typo or uninitialized attribute | Check `__dict__`, initialize in `__init__` |
| Missing parent init | Forgot `super().__init__()` | Always call parent's `__init__` |
| Mutable default | `def __init__(self, items=[])` | Use `items=None`, then `items = items or []` |
| NoneType error | Accessing uninitialized attribute | Initialize properly or check for None |
| Circular import | A imports B, B imports A | Restructure or import inside function |

---

## Pro Tip: Enable Python's Debug Mode

```bash
# Run with verbose import debugging
python3 -v your_script.py

# Run with optimization off (enables assert)
python3 -O your_script.py

# Run with debugging info
python3 -d your_script.py
```

Or add breakpoints in code:
```python
def problematic_method(self):
    breakpoint()  # Python 3.7+ - drops into debugger
    # ... rest of code
```
