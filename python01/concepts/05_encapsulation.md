# Encapsulation: Protecting Your Data 🔒

## What is Encapsulation?

Encapsulation is about:
1. **Bundling** data (attributes) and methods that work on that data into a single unit (class)
2. **Restricting** direct access to some of the object's components
3. **Controlling** how data is accessed and modified

Think of it like a car: you use the steering wheel and pedals (public interface), but you don't directly manipulate the engine internals (private implementation).

---

## The C Way: Opaque Pointers

In C, you achieve encapsulation with opaque pointers:

```c
// stack.h - Public interface
typedef struct Stack Stack;  // Forward declaration (opaque)

Stack *stack_create(void);
void stack_destroy(Stack *s);
void stack_push(Stack *s, int value);
int stack_pop(Stack *s);
int stack_peek(Stack *s);
int stack_is_empty(Stack *s);

// stack.c - Private implementation
#include "stack.h"
#include <stdlib.h>

struct Stack {
    int *data;      // Hidden from users!
    int top;        // Hidden from users!
    int capacity;   // Hidden from users!
};

// Users can ONLY use the functions, not access struct members
```

**The user can't do:** `s->data[0]` or `s->top++`

---

## Python's Approach: Convention Over Enforcement

Python doesn't have true private members like C++ or Java. Instead, it uses **naming conventions**:

| Prefix | Convention | Meaning |
|--------|------------|---------|
| `name` | Public | Use freely |
| `_name` | Protected | "Internal use, but accessible" |
| `__name` | Private | Name mangled to prevent access |

---

## Public Attributes

```python
class Person:
    def __init__(self, name, age):
        self.name = name  # Public - anyone can access
        self.age = age    # Public - anyone can access

p = Person("Alice", 30)
print(p.name)      # "Alice" - direct access
p.age = 31         # Direct modification
print(p.age)       # 31
```

**Problem:** No validation, no control!

```python
p.age = -500       # Valid Python, but nonsense!
p.age = "hello"    # Also valid, but wrong type!
```

---

## Protected Attributes (Single Underscore)

The single underscore `_` is a **convention** that says "treat this as internal":

```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance  # Protected by convention
    
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
    
    def get_balance(self):
        return self._balance

account = BankAccount(1000)

# Convention says DON'T do this:
account._balance = 999999  # But Python allows it!

# Do this instead:
print(account.get_balance())
```

**The underscore is just a signal to other developers: "Hey, this is internal, don't touch it directly!"**

---

## Private Attributes (Double Underscore)

Double underscore `__` triggers **name mangling**:

```python
class Secret:
    def __init__(self):
        self.public = "anyone can see"
        self._protected = "convention: internal"
        self.__private = "name mangled!"

s = Secret()
print(s.public)      # Works
print(s._protected)  # Works (but shouldn't be used)
print(s.__private)   # AttributeError!
```

### What's Name Mangling?

Python transforms `__private` to `_ClassName__private`:

```python
>>> s = Secret()
>>> s.__dict__
{'public': 'anyone can see', 
 '_protected': 'convention: internal', 
 '_Secret__private': 'name mangled!'}

>>> s._Secret__private  # You CAN access it this way
'name mangled!'
```

**Purpose:** Prevent accidental access, not security!

### Memory Diagram

```
Secret instance
┌─────────────────────────────────────┐
│ __dict__:                           │
│   'public' ────────────► "anyone can see"      │
│   '_protected' ────────► "convention: internal"│
│   '_Secret__private' ──► "name mangled!"       │
│                          ↑                      │
│   (Note: __private becomes _Secret__private)   │
└─────────────────────────────────────┘
```

---

## Getters and Setters: The Explicit Way

Like C's accessor functions:

```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    # Getter
    def get_celsius(self):
        return self._celsius
    
    # Setter with validation
    def set_celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value
    
    # Getter for derived value
    def get_fahrenheit(self):
        return self._celsius * 9/5 + 32

temp = Temperature(25)
print(temp.get_celsius())     # 25
print(temp.get_fahrenheit())  # 77.0

temp.set_celsius(100)         # Valid
temp.set_celsius(-300)        # Raises ValueError!
```

**C comparison:**
```c
struct Temperature {
    double _celsius;  // "Protected"
};

double temperature_get_celsius(struct Temperature *t) {
    return t->_celsius;
}

void temperature_set_celsius(struct Temperature *t, double value) {
    if (value < -273.15) {
        // Handle error
    }
    t->_celsius = value;
}
```

---

## The Python Way: Properties (Preferred!)

Python has a cleaner approach using `@property`:

```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    @property
    def celsius(self):
        """Getter for celsius"""
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        """Setter for celsius with validation"""
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value
    
    @property
    def fahrenheit(self):
        """Read-only property (no setter)"""
        return self._celsius * 9/5 + 32

temp = Temperature(25)

# Looks like attribute access, but calls the property!
print(temp.celsius)      # Calls getter → 25
print(temp.fahrenheit)   # Calls getter → 77.0

temp.celsius = 100       # Calls setter
print(temp.celsius)      # 100

temp.celsius = -300      # Calls setter → ValueError!

temp.fahrenheit = 50     # AttributeError: can't set (no setter defined)
```

### How Properties Work

```
temp.celsius          temp._celsius
     │                      │
     ▼                      ▼
┌─────────────┐       ┌─────────┐
│ @property   │       │   25    │
│ getter      │ ◄───► │ (actual │
│ + setter    │       │  data)  │
└─────────────┘       └─────────┘
     │
     ▼
  Validation,
  Computation,
  Side effects
```

---

## Property Decorator Anatomy

```python
class Example:
    def __init__(self, value):
        self._value = value
    
    @property                    # Defines the getter
    def value(self):             # Property name
        print("Getter called")
        return self._value
    
    @value.setter                # Defines the setter
    def value(self, new_value):  # Same name as property!
        print(f"Setter called with {new_value}")
        self._value = new_value
    
    @value.deleter               # Optional: defines deletion behavior
    def value(self):
        print("Deleter called")
        del self._value

e = Example(10)
print(e.value)    # Getter called → 10
e.value = 20      # Setter called with 20
del e.value       # Deleter called
```

---

## Why Use Encapsulation?

### 1. Validation

```python
class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if not isinstance(value, int):
            raise TypeError("Age must be an integer")
        if value < 0 or value > 150:
            raise ValueError("Age must be between 0 and 150")
        self._age = value

p = Person("Alice", 30)
p.age = 31        # Valid
p.age = "thirty"  # TypeError!
p.age = -5        # ValueError!
```

### 2. Computed Properties

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def radius(self):
        return self._radius
    
    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("Radius cannot be negative")
        self._radius = value
    
    @property
    def diameter(self):
        return self._radius * 2
    
    @property
    def area(self):
        import math
        return math.pi * self._radius ** 2
    
    @property
    def circumference(self):
        import math
        return 2 * math.pi * self._radius

c = Circle(5)
print(c.radius)        # 5
print(c.diameter)      # 10
print(c.area)          # 78.54...
print(c.circumference) # 31.42...

c.radius = 10
print(c.area)          # 314.16... (automatically updated!)
```

### 3. Lazy Computation

```python
class DataLoader:
    def __init__(self, filename):
        self._filename = filename
        self._data = None  # Not loaded yet!
    
    @property
    def data(self):
        if self._data is None:
            print("Loading data from file...")
            # Expensive operation, only done when needed
            with open(self._filename) as f:
                self._data = f.read()
        return self._data

loader = DataLoader("big_file.txt")
# Data not loaded yet!

print(loader.data)  # NOW it loads
print(loader.data)  # Returns cached data, no reload
```

### 4. Interface Stability

```python
# Version 1: Simple attribute
class PersonV1:
    def __init__(self, first_name, last_name):
        self.name = f"{first_name} {last_name}"

# Version 2: Changed internal storage, but same interface!
class PersonV2:
    def __init__(self, first_name, last_name):
        self._first = first_name
        self._last = last_name
    
    @property
    def name(self):
        return f"{self._first} {self._last}"

# Code using PersonV1 works unchanged with PersonV2!
# p.name still works exactly the same way
```

---

## C Comparison: Encapsulation Patterns

### C Pattern (Explicit Functions)
```c
struct Counter {
    int _value;  // "Protected"
};

int counter_get(struct Counter *c) {
    return c->_value;
}

void counter_set(struct Counter *c, int value) {
    if (value < 0) {
        // Error handling
        return;
    }
    c->_value = value;
}

void counter_increment(struct Counter *c) {
    c->_value++;
}
```

### Python Equivalent (Properties)
```python
class Counter:
    def __init__(self, value=0):
        self._value = value
    
    @property
    def value(self):
        return self._value
    
    @value.setter
    def value(self, new_value):
        if new_value < 0:
            raise ValueError("Value cannot be negative")
        self._value = new_value
    
    def increment(self):
        self._value += 1
```

---

## REPL Experiments

```python
# 1. Explore name mangling
>>> class Test:
...     def __init__(self):
...         self.__secret = 42
...
>>> t = Test()
>>> t.__secret  # Error!
AttributeError
>>> t._Test__secret  # Name mangled version
42
>>> t.__dict__
{'_Test__secret': 42}

# 2. Properties in action
>>> class Square:
...     def __init__(self, side):
...         self._side = side
...     @property
...     def side(self):
...         return self._side
...     @side.setter
...     def side(self, value):
...         print(f"Setting side to {value}")
...         self._side = value
...     @property
...     def area(self):
...         return self._side ** 2
...
>>> s = Square(5)
>>> s.area
25
>>> s.side = 10
Setting side to 10
>>> s.area
100

# 3. Read-only property
>>> s.area = 50
AttributeError: can't set attribute
```

---

## Best Practices

1. **Start with public attributes** - don't over-engineer
2. **Use properties when you need control** - validation, computation
3. **Use `_single_underscore`** for internal attributes
4. **Use `__double_underscore`** sparingly - only when subclass collision is a concern
5. **Properties maintain backward compatibility** - you can add them later without breaking existing code

---

## Key Takeaways

1. **Encapsulation** = bundling data + methods and controlling access
2. **Python uses conventions**, not enforcement
3. `_name` = protected (convention: don't use externally)
4. `__name` = private (name mangled to `_ClassName__name`)
5. **`@property`** = Pythonic way to create getters/setters
6. Properties look like attributes but call methods
7. Use properties for: validation, computation, lazy loading, interface stability
8. **Start simple, add properties when needed**
