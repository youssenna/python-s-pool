# Inheritance and `super()`: Building on Existing Code 🧬

## What is Inheritance?

Inheritance lets you create a new class (child/derived) based on an existing class (parent/base). The child inherits all attributes and methods from the parent, and can add or override them.

**Real-world analogy:**
- Parent: `Vehicle` - has wheels, can move
- Child: `Car` - inherits from Vehicle, adds steering wheel, 4 doors
- Child: `Motorcycle` - inherits from Vehicle, adds handlebars, 2 wheels

---

## The C Way: Manual Struct Embedding

C doesn't have inheritance, but you can simulate it:

```c
#include <stdio.h>

// "Base class"
struct Animal {
    char *name;
    int age;
};

void animal_speak(struct Animal *a) {
    printf("%s makes a sound\n", a->name);
}

// "Derived class" - embed the base struct
struct Dog {
    struct Animal base;  // "Inherits" from Animal
    char *breed;         // Dog-specific field
};

void dog_speak(struct Dog *d) {
    printf("%s says: Woof!\n", d->base.name);
}

int main(void) {
    struct Dog fido;
    fido.base.name = "Fido";
    fido.base.age = 3;
    fido.breed = "Labrador";
    
    // Access "inherited" fields through .base
    printf("Name: %s, Breed: %s\n", fido.base.name, fido.breed);
    dog_speak(&fido);
    
    // Can cast to base type for polymorphism
    animal_speak((struct Animal *)&fido);
    return 0;
}
```

**Problems with C approach:**
- Verbose syntax (`fido.base.name`)
- Manual pointer casting for polymorphism
- No automatic method inheritance

---

## Python Inheritance Syntax

```python
class ParentClass:
    # Parent class definition
    pass

class ChildClass(ParentClass):  # Inherits from ParentClass
    # Child class definition
    pass
```

### Basic Example

```python
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def speak(self):
        return f"{self.name} makes a sound"
    
    def describe(self):
        return f"{self.name} is {self.age} years old"

class Dog(Animal):  # Dog inherits from Animal
    pass  # No additional code yet

# Dog automatically has everything Animal has!
fido = Dog("Fido", 3)
print(fido.name)       # "Fido" - inherited attribute
print(fido.speak())    # "Fido makes a sound" - inherited method
print(fido.describe()) # "Fido is 3 years old" - inherited method
```

---

## Memory Diagram: Inheritance

```
CLASS HIERARCHY                    INSTANCE
┌─────────────────────┐           ┌─────────────────────┐
│ class Animal        │           │ Dog instance (fido) │
│   __init__          │           │   name: "Fido"      │
│   speak             │           │   age: 3            │
│   describe          │           │   __class__: Dog    │
└─────────────────────┘           └─────────────────────┘
          ↑                               │
          │ inherits                      │ looks up methods
          │                               ▼
┌─────────────────────┐           Method Resolution Order:
│ class Dog(Animal)   │           Dog → Animal → object
│   (no methods yet)  │           
└─────────────────────┘

When you call fido.speak():
1. Python looks in Dog class → not found
2. Python looks in Animal class → found!
3. Python calls Animal.speak(fido)
```

---

## Overriding Methods

Child classes can **override** (replace) parent methods:

```python
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound"

class Dog(Animal):
    def speak(self):  # Override parent's speak
        return f"{self.name} says: Woof!"

class Cat(Animal):
    def speak(self):  # Different override
        return f"{self.name} says: Meow!"

# Each class uses its own version of speak()
animals = [Dog("Fido"), Cat("Whiskers"), Animal("Unknown")]

for animal in animals:
    print(animal.speak())
```

Output:
```
Fido says: Woof!
Whiskers says: Meow!
Unknown makes a sound
```

**This is polymorphism:** same method name, different behavior!

---

## The `super()` Function

`super()` gives you access to the parent class. Use it to:
1. Call the parent's `__init__` when overriding
2. Extend (not replace) parent methods

### Using `super()` in `__init__`

```python
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)  # Call parent's __init__
        self.breed = breed           # Add dog-specific attribute

fido = Dog("Fido", 3, "Labrador")
print(fido.name)   # "Fido" - from Animal.__init__
print(fido.age)    # 3 - from Animal.__init__
print(fido.breed)  # "Labrador" - from Dog.__init__
```

### Memory During Construction

```
Step 1: Dog("Fido", 3, "Labrador") called
        → Python creates empty Dog instance
        
Step 2: Dog.__init__(self, "Fido", 3, "Labrador") runs
        
Step 3: super().__init__("Fido", 3) is called
        → Animal.__init__(self, "Fido", 3) runs
        → self.name = "Fido"
        → self.age = 3
        
        ┌─────────────────────┐
        │ Dog instance        │
        │   name: "Fido"      │
        │   age: 3            │
        └─────────────────────┘
        
Step 4: Back in Dog.__init__
        → self.breed = "Labrador"
        
        ┌─────────────────────┐
        │ Dog instance        │
        │   name: "Fido"      │
        │   age: 3            │
        │   breed: "Labrador" │
        └─────────────────────┘
```

---

## Extending Methods with `super()`

Instead of replacing a method, you can extend it:

```python
class Logger:
    def log(self, message):
        print(f"[LOG] {message}")

class TimestampLogger(Logger):
    def log(self, message):
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        super().log(f"{timestamp} - {message}")  # Call parent's log

logger = TimestampLogger()
logger.log("User logged in")
# [LOG] 2024-01-15 10:30:45 - User logged in
```

---

## What is `super()` Really?

`super()` returns a **proxy object** that delegates method calls to the parent class:

```python
>>> class Parent:
...     def greet(self):
...         return "Hello from Parent"
...
>>> class Child(Parent):
...     def greet(self):
...         return "Hello from Child"
...     def parent_greet(self):
...         return super().greet()
...
>>> c = Child()
>>> c.greet()
'Hello from Child'
>>> c.parent_greet()
'Hello from Parent'

>>> super(Child, c)
<super: <class 'Child'>, <Child object>>
>>> super(Child, c).greet()
'Hello from Parent'
```

---

## Method Resolution Order (MRO)

When you access a method, Python searches in a specific order:

```python
class A:
    def method(self):
        return "A"

class B(A):
    def method(self):
        return "B"

class C(A):
    def method(self):
        return "C"

class D(B, C):  # Multiple inheritance!
    pass

print(D.__mro__)
# (<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>)

d = D()
print(d.method())  # "B" - found first in MRO
```

**MRO Diagram:**
```
        object
          ↑
          A
         / \
        B   C
         \ /
          D

Search order: D → B → C → A → object
```

---

## Common Inheritance Patterns

### Pattern 1: Simple Extension

```python
class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    
    def start(self):
        return f"{self.brand} is starting"

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model
    
    def honk(self):
        return "Beep beep!"

my_car = Car("Toyota", "Camry")
print(my_car.start())  # Inherited
print(my_car.honk())   # Car-specific
```

### Pattern 2: Template Method

```python
class Report:
    def generate(self):
        return f"""
{self.header()}
{self.body()}
{self.footer()}
"""
    
    def header(self):
        return "=== Report ==="
    
    def body(self):
        raise NotImplementedError("Subclass must implement body()")
    
    def footer(self):
        return "=== End ==="

class SalesReport(Report):
    def body(self):
        return "Sales data: $10,000"

class InventoryReport(Report):
    def body(self):
        return "Items in stock: 500"

print(SalesReport().generate())
print(InventoryReport().generate())
```

### Pattern 3: Mixin Classes

```python
class JsonMixin:
    """Adds JSON serialization capability"""
    def to_json(self):
        import json
        return json.dumps(self.__dict__)

class XmlMixin:
    """Adds XML serialization capability"""
    def to_xml(self):
        parts = [f"<{self.__class__.__name__}>"]
        for key, value in self.__dict__.items():
            parts.append(f"  <{key}>{value}</{key}>")
        parts.append(f"</{self.__class__.__name__}>")
        return "\n".join(parts)

class Person(JsonMixin, XmlMixin):
    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person("Alice", 30)
print(p.to_json())
print(p.to_xml())
```

---

## C vs Python Comparison

| Feature | C (Struct Embedding) | Python (Inheritance) |
|---------|---------------------|---------------------|
| Syntax | `struct Child { struct Parent base; ... }` | `class Child(Parent):` |
| Accessing parent | `child.base.attr` | `child.attr` (automatic) |
| Method override | Define new function with same name | Define method with same name |
| Call parent method | Cast pointer, call function | `super().method()` |
| Multiple inheritance | Nested structs | `class Child(Parent1, Parent2):` |

---

## Common Mistakes

### Mistake 1: Forgetting to Call `super().__init__()`

```python
class Parent:
    def __init__(self, name):
        self.name = name

class Child(Parent):
    def __init__(self, name, age):
        # Forgot: super().__init__(name)
        self.age = age

c = Child("Alice", 30)
print(c.age)   # 30
print(c.name)  # AttributeError: 'Child' object has no attribute 'name'
```

### Mistake 2: Wrong Argument to `super().__init__()`

```python
class Parent:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Child(Parent):
    def __init__(self, x, y, z):
        super().__init__(x)  # Forgot y!
        self.z = z

c = Child(1, 2, 3)
# TypeError: __init__() missing 1 required positional argument: 'y'
```

### Mistake 3: Infinite Recursion with `super()`

```python
class Wrong:
    def method(self):
        super().method()  # Wrong class has no parent with this method!

w = Wrong()
w.method()
# AttributeError: 'super' object has no attribute 'method'
```

---

## `isinstance()` and `issubclass()`

Check inheritance relationships:

```python
class Animal:
    pass

class Dog(Animal):
    pass

fido = Dog()

# isinstance - check if object is instance of class (or parent)
print(isinstance(fido, Dog))     # True
print(isinstance(fido, Animal))  # True - Dog inherits from Animal
print(isinstance(fido, object))  # True - everything inherits from object

# issubclass - check class inheritance
print(issubclass(Dog, Animal))   # True
print(issubclass(Animal, Dog))   # False
print(issubclass(Dog, Dog))      # True - a class is subclass of itself
```

---

## REPL Experiments

```python
# 1. Explore the MRO
>>> class A:
...     pass
...
>>> class B(A):
...     pass
...
>>> B.__mro__
(<class '__main__.B'>, <class '__main__.A'>, <class 'object'>)

# 2. See super() in action
>>> class Parent:
...     def greet(self):
...         return "Parent says hi"
...
>>> class Child(Parent):
...     def greet(self):
...         parent_greeting = super().greet()
...         return f"{parent_greeting}, and Child says hello"
...
>>> Child().greet()
"Parent says hi, and Child says hello"

# 3. Check what super() returns
>>> class Test(Parent):
...     pass
...
>>> t = Test()
>>> super(Test, t)
<super: <class 'Test'>, <Test object>>

# 4. Explore __bases__
>>> Child.__bases__
(<class '__main__.Parent'>,)
>>> object.__bases__
()  # object has no parent
```

---

## When to Use Inheritance

**Good uses:**
- "Is-a" relationship: Dog IS AN Animal
- Sharing common behavior
- Creating specialized versions

**Avoid when:**
- "Has-a" relationship: Car HAS AN Engine (use composition instead)
- Only sharing a few methods (use mixins or composition)
- Deep inheritance hierarchies (keep it shallow!)

```python
# Composition over inheritance example
class Engine:
    def start(self):
        return "Vroom!"

class Car:
    def __init__(self):
        self.engine = Engine()  # HAS-A, not IS-A
    
    def start(self):
        return self.engine.start()
```

---

## Key Takeaways

1. **Inheritance** = child class gets all of parent's attributes/methods
2. Use `class Child(Parent):` syntax
3. **Override** methods by defining them in the child class
4. **`super()`** gives access to parent class methods
5. **Always call `super().__init__()`** when overriding `__init__`
6. **MRO** determines method lookup order
7. Use `isinstance()` and `issubclass()` to check relationships
8. Prefer **composition over inheritance** for "has-a" relationships
9. Keep inheritance hierarchies **shallow** (2-3 levels max)
