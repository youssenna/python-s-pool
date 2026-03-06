# Classes and Objects: Blueprint vs Instance 🏗️

## The C Way: Structs

In C, you group related data using structs:

```c
// Define the blueprint (struct definition)
struct Person {
    char *name;
    int age;
};

// Create an instance (variable of struct type)
int main(void) {
    struct Person alice;
    alice.name = "Alice";
    alice.age = 30;
    
    printf("Name: %s, Age: %d\n", alice.name, alice.age);
    return 0;
}
```

A struct is a **blueprint** that describes what data a Person has.  
A struct variable is an **instance** - actual memory holding real data.

---

## The Python Way: Classes

```python
# Define the blueprint (class definition)
class Person:
    pass  # Empty for now

# Create an instance (object of the class)
alice = Person()
alice.name = "Alice"
alice.age = 30

print(f"Name: {alice.name}, Age: {alice.age}")
```

A class is a **blueprint** - it describes what an object can be.  
An object is an **instance** - it's a real thing created from the blueprint.

---

## Memory Diagram: Class vs Object

```
CLASS (Blueprint)                    OBJECT (Instance)
┌─────────────────────┐              ┌─────────────────────┐
│ class Person        │              │ Person instance     │
│   (type object)     │  ──creates→  │                     │
│                     │              │   name: "Alice"     │
│   __name__: 'Person'│              │   age: 30           │
│   __bases__: (object,)│            │   __class__: Person │
└─────────────────────┘              └─────────────────────┘
        ↑                                    │
        └────────────── points to ───────────┘
```

**Key insight:** In Python, BOTH the class and the object exist in memory!

---

## C Struct vs Python Class

| Feature | C Struct | Python Class |
|---------|----------|--------------|
| Data storage | Fixed fields at compile time | Dynamic fields at runtime |
| Methods | Not possible (use separate functions) | Built-in support |
| Inheritance | Manual (embed struct in struct) | Native support |
| Memory allocation | Stack or explicit malloc | Automatic (heap) |
| Adding fields | Impossible after definition | Anytime! |

### Adding Fields Dynamically

**C (Impossible):**
```c
struct Person alice;
alice.name = "Alice";
alice.email = "alice@email.com";  // ERROR! 'email' is not a member
```

**Python (Easy):**
```python
alice = Person()
alice.name = "Alice"
alice.email = "alice@email.com"  # Works! Field added at runtime
```

---

## The `class` Keyword

```python
class ClassName:
    # Class body goes here
    pass
```

- `class` - keyword to define a new class
- `ClassName` - name (PascalCase by convention)
- `:` - starts the class body (indented block)
- `pass` - placeholder for empty body

### Class with Attributes

```python
class Dog:
    species = "Canis familiaris"  # Class attribute (shared by ALL dogs)
```

```python
>>> Dog.species
'Canis familiaris'
>>> fido = Dog()
>>> fido.species
'Canis familiaris'
>>> rex = Dog()
>>> rex.species
'Canis familiaris'
```

**Memory Diagram - Class Attributes:**
```
CLASS (shared memory)
┌─────────────────────────────┐
│ class Dog                   │
│   species: "Canis familiaris"│
└─────────────────────────────┘
        ↑           ↑
        │           │
┌───────┴───┐   ┌───┴───────┐
│ fido      │   │ rex       │
│ (no own   │   │ (no own   │
│  species) │   │  species) │
└───────────┘   └───────────┘

Both fido and rex look UP to the class for 'species'
```

---

## Creating Objects: Instantiation

```python
class Car:
    pass

# Create instances
car1 = Car()  # Call the class like a function!
car2 = Car()
car3 = Car()
```

**What happens when you call `Car()`:**
1. Python allocates memory for a new object
2. Python sets `__class__` to point to `Car`
3. Python calls `__init__` if it exists (more on this later)
4. Python returns the new object

**Memory after creating 3 cars:**
```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ Car object  │     │ Car object  │     │ Car object  │
│ id: 0x7f001 │     │ id: 0x7f002 │     │ id: 0x7f003 │
└─────────────┘     └─────────────┘     └─────────────┘
      ↑                   ↑                   ↑
      │                   │                   │
    car1                car2                car3

Each variable holds a REFERENCE to a different object!
```

---

## Object Identity vs Equality

```python
car1 = Car()
car2 = Car()
car3 = car1  # Same reference!

print(car1 is car2)  # False - different objects
print(car1 is car3)  # True - same object
print(id(car1))      # Memory address
print(id(car3))      # Same memory address!
```

**C Comparison:**
```c
struct Car car1;
struct Car car2;
struct Car *car3 = &car1;  // Pointer to car1

// car1 == car2 would compare struct contents (if you implement it)
// car3 == &car1 compares addresses (like Python's 'is')
```

---

## Instance Attributes vs Class Attributes

### Class Attributes (Shared)

```python
class Counter:
    count = 0  # Class attribute - ONE copy for all instances
    
c1 = Counter()
c2 = Counter()

Counter.count = 5  # Modify through the class

print(c1.count)  # 5
print(c2.count)  # 5 - Both see the change!
```

### Instance Attributes (Separate)

```python
class Person:
    pass

alice = Person()
alice.name = "Alice"  # Instance attribute - only alice has this

bob = Person()
bob.name = "Bob"      # Different instance attribute

print(alice.name)  # "Alice"
print(bob.name)    # "Bob"
```

**Memory Diagram:**
```
CLASS
┌─────────────────────┐
│ class Person        │
│   (no class attrs)  │
└─────────────────────┘

INSTANCES
┌─────────────────────┐     ┌─────────────────────┐
│ alice               │     │ bob                 │
│   name: "Alice"     │     │   name: "Bob"       │
│   __dict__: {...}   │     │   __dict__: {...}   │
└─────────────────────┘     └─────────────────────┘

Each instance has its OWN __dict__ storing its attributes
```

---

## The `__dict__` Attribute

Every object has a `__dict__` that stores its attributes:

```python
>>> alice = Person()
>>> alice.name = "Alice"
>>> alice.age = 30
>>> alice.__dict__
{'name': 'Alice', 'age': 30}

>>> bob = Person()
>>> bob.__dict__
{}  # Empty - bob has no attributes yet
```

**This is how Python stores attributes - in a dictionary!**

---

## Everything is an Object

Mind-blowing Python fact:

```python
>>> type(42)
<class 'int'>

>>> type("hello")
<class 'str'>

>>> type([1, 2, 3])
<class 'list'>

>>> def my_func():
...     pass
>>> type(my_func)
<class 'function'>

>>> type(Person)
<class 'type'>  # Even classes are objects!
```

**C Comparison:**
In C, `42` is just bytes in memory. In Python, `42` is an **object** of class `int`!

```
┌─────────────────────────────────────────────────┐
│                  Python Universe                │
│                                                 │
│   Everything is an object!                      │
│                                                 │
│   42 ──────→ instance of 'int'                  │
│   "hello" ──→ instance of 'str'                 │
│   [1,2,3] ──→ instance of 'list'                │
│   Person ───→ instance of 'type' (metaclass!)   │
│   type ─────→ instance of 'type' (itself!)      │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## Why Use Classes?

### 1. Group Related Data

```python
# Without classes (just like C structs)
player1_name = "Mario"
player1_health = 100
player1_x = 0
player1_y = 0

player2_name = "Luigi"
player2_health = 100
player2_x = 10
player2_y = 0

# With classes - much cleaner!
class Player:
    pass

player1 = Player()
player1.name = "Mario"
player1.health = 100
player1.x = 0
player1.y = 0

player2 = Player()
player2.name = "Luigi"
player2.health = 100
player2.x = 10
player2.y = 0
```

### 2. Attach Behavior (Methods - covered next)

```python
class Player:
    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            print(f"{self.name} is defeated!")
```

### 3. Model Real-World Concepts

```python
class BankAccount:
    pass

class Car:
    pass

class Student:
    pass
```

---

## Common Patterns

### Pattern 1: Empty Class (Data Container)

```python
class Point:
    pass

p = Point()
p.x = 10
p.y = 20
```

### Pattern 2: Class with Defaults

```python
class Settings:
    theme = "dark"
    font_size = 14
    auto_save = True
```

### Pattern 3: Creating Multiple Related Objects

```python
class Coordinate:
    pass

origin = Coordinate()
origin.x = 0
origin.y = 0

destination = Coordinate()
destination.x = 100
destination.y = 200

# List of coordinates
waypoints = [origin, destination]
```

---

## REPL Experiments

Try these in Python REPL:

```python
# 1. Create a class and explore it
>>> class Box:
...     pass
...
>>> Box
>>> type(Box)
>>> Box.__name__
>>> Box.__bases__

# 2. Create instances and compare
>>> b1 = Box()
>>> b2 = Box()
>>> b1 is b2
>>> id(b1)
>>> id(b2)

# 3. Add attributes dynamically
>>> b1.width = 10
>>> b1.height = 20
>>> b1.__dict__
>>> b2.__dict__

# 4. Check if attribute exists
>>> hasattr(b1, 'width')
>>> hasattr(b2, 'width')
>>> getattr(b1, 'width')
>>> getattr(b2, 'width', 'default')  # With default value
```

---

## Key Takeaways

1. **Class** = Blueprint/Template (like C struct definition)
2. **Object/Instance** = Real thing created from blueprint (like C struct variable)
3. Use `ClassName()` to create a new instance
4. Attributes can be added dynamically (unlike C struct fields)
5. Each instance has its own `__dict__` storing its attributes
6. Class attributes are shared; instance attributes are separate
7. In Python, **everything** is an object - even classes themselves!
