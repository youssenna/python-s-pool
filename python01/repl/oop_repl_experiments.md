# OOP REPL Experiments 🧪

## How to Start

```bash
python3
```

---

## Experiment 1: What is `__name__`?

```python
>>> __name__
'__main__'
```

**Why `'__main__'`?** When you run code directly in REPL or as a script, Python sets `__name__` to `'__main__'`. This is how Python knows "this is the entry point."

**Try this:**
```python
>>> import math
>>> math.__name__
'math'
```

When you **import** a module, its `__name__` is the module's name, NOT `'__main__'`!

---

## Experiment 2: Creating Your First Class

```python
>>> class Dog:
...     pass
...
>>> Dog
<class '__main__.Dog'>
>>> type(Dog)
<class 'type'>
```

**Key insight:** A class is just an object of type `type`! Everything in Python is an object.

```python
>>> fido = Dog()
>>> fido
<__main__.Dog object at 0x7f...>
>>> type(fido)
<class '__main__.Dog'>
```

**Memory Diagram:**
```
HEAP MEMORY:
┌─────────────────────┐
│ class Dog (type)    │ ◄── Dog points here
│   __name__: 'Dog'   │
│   __bases__: (object,) │
└─────────────────────┘

┌─────────────────────┐
│ Dog instance        │ ◄── fido points here
│   __class__: Dog    │
└─────────────────────┘
```

---

## Experiment 3: Adding Attributes

```python
>>> fido.name = "Fido"
>>> fido.age = 3
>>> fido.__dict__
{'name': 'Fido', 'age': 3}
```

**C Comparison:** This is like having a dynamic struct where you can add fields at runtime!

```c
// In C, you'd need to predefine:
struct Dog {
    char *name;
    int age;
};
// And you CAN'T add new fields later!
```

```python
>>> rex = Dog()
>>> rex.__dict__
{}  # Empty! Each instance has its own dictionary
>>> rex.breed = "German Shepherd"  # Add whatever you want!
```

---

## Experiment 4: Understanding `self`

```python
>>> class Cat:
...     def meow(self):
...         print(f"I am {self}")
...
>>> whiskers = Cat()
>>> whiskers.meow()
I am <__main__.Cat object at 0x7f...>
```

**What is `self`?** It's the instance calling the method! Python automatically passes it.

```python
>>> Cat.meow(whiskers)  # Equivalent to whiskers.meow()
I am <__main__.Cat object at 0x7f...>
```

**The magic revealed:** `instance.method()` is syntactic sugar for `Class.method(instance)`!

---

## Experiment 5: The `__init__` Constructor

```python
>>> class Person:
...     def __init__(self, name, age):
...         print(f"__init__ called with self={self}")
...         self.name = name
...         self.age = age
...
>>> bob = Person("Bob", 30)
__init__ called with self=<__main__.Person object at 0x7f...>
>>> bob.name
'Bob'
>>> bob.__dict__
{'name': 'Bob', 'age': 30}
```

**When does `__init__` run?** Automatically when you call `Person(...)`!

**Memory during construction:**
```
Step 1: Python creates empty object
┌─────────────────┐
│ Person instance │
│   __dict__: {}  │
└─────────────────┘

Step 2: __init__ runs, adds attributes
┌────────────────────────┐
│ Person instance        │
│   name: 'Bob'          │
│   age: 30              │
└────────────────────────┘
```

---

## Experiment 6: Private Attributes (Name Mangling)

```python
>>> class Secret:
...     def __init__(self):
...         self.public = "anyone can see"
...         self._protected = "convention says don't touch"
...         self.__private = "name mangled!"
...
>>> s = Secret()
>>> s.public
'anyone can see'
>>> s._protected
'convention says don\'t touch'
>>> s.__private
AttributeError: 'Secret' object has no attribute '__private'
```

**Wait, where did it go?**
```python
>>> s.__dict__
{'public': 'anyone can see', '_protected': 'convention says don\'t touch', '_Secret__private': 'name mangled!'}
>>> s._Secret__private
'name mangled!'
```

Python "mangles" `__name` to `_ClassName__name` to prevent accidental access!

---

## Experiment 7: Inheritance in Action

```python
>>> class Animal:
...     def __init__(self, name):
...         self.name = name
...     def speak(self):
...         return "..."
...
>>> class Dog(Animal):
...     def speak(self):
...         return "Woof!"
...
>>> buddy = Dog("Buddy")
>>> buddy.name  # Inherited from Animal.__init__
'Buddy'
>>> buddy.speak()  # Overridden in Dog
'Woof!'
```

**Method Resolution Order (MRO):**
```python
>>> Dog.__mro__
(<class '__main__.Dog'>, <class '__main__.Animal'>, <class 'object'>)
```

Python looks for methods in this order: Dog → Animal → object

---

## Experiment 8: Understanding `super()`

```python
>>> class Vehicle:
...     def __init__(self, brand):
...         self.brand = brand
...         print(f"Vehicle.__init__ called: brand={brand}")
...
>>> class Car(Vehicle):
...     def __init__(self, brand, model):
...         super().__init__(brand)  # Call parent's __init__
...         self.model = model
...         print(f"Car.__init__ called: model={model}")
...
>>> my_car = Car("Toyota", "Camry")
Vehicle.__init__ called: brand=Toyota
Car.__init__ called: model=Camry
>>> my_car.brand
'Toyota'
>>> my_car.model
'Camry'
```

**What does `super()` return?**
```python
>>> super(Car, my_car)
<super: <class 'Car'>, <Car object>>
```

It's a proxy object that delegates to the parent class!

---

## Experiment 9: Static vs Class Methods

```python
>>> class Counter:
...     count = 0  # Class attribute (shared by all)
...     
...     def __init__(self):
...         Counter.count += 1
...     
...     @staticmethod
...     def describe():
...         return "I count things"
...     
...     @classmethod
...     def get_count(cls):
...         return f"Created {cls.count} instances"
...
>>> Counter.describe()  # No instance needed
'I count things'
>>> Counter.get_count()
'Created 0 instances'
>>> c1 = Counter()
>>> c2 = Counter()
>>> Counter.get_count()
'Created 2 instances'
```

**Key difference:**
- `@staticmethod`: No access to instance (`self`) or class (`cls`)
- `@classmethod`: Gets class (`cls`) as first argument

---

## Experiment 10: Nested Classes

```python
>>> class Outer:
...     class Inner:
...         def greet(self):
...             return "Hello from Inner!"
...
>>> Outer.Inner
<class '__main__.Outer.Inner'>
>>> inner_obj = Outer.Inner()
>>> inner_obj.greet()
'Hello from Inner!'
```

**Important:** Inner class does NOT automatically have access to Outer!

```python
>>> class Outer2:
...     value = 42
...     class Inner2:
...         def get_outer_value(self):
...             return Outer2.value  # Must reference by name
...
>>> Outer2.Inner2().get_outer_value()
42
```

---

## Experiment 11: Everything is an Object

```python
>>> def my_func():
...     pass
...
>>> type(my_func)
<class 'function'>
>>> my_func.__class__.__bases__
(<class 'object'>,)
>>> isinstance(42, object)
True
>>> isinstance("hello", object)
True
>>> isinstance(None, object)
True
```

**Mind-blowing fact:** Even `object` and `type` are objects!
```python
>>> type(object)
<class 'type'>
>>> type(type)
<class 'type'>  # type is an instance of itself!
```

---

## Quick Reference: Useful Introspection

```python
>>> dir(obj)           # List all attributes/methods
>>> obj.__dict__       # Instance's attribute dictionary
>>> obj.__class__      # The class that created this instance
>>> Class.__bases__    # Parent classes
>>> Class.__mro__      # Method Resolution Order
>>> hasattr(obj, 'x')  # Check if attribute exists
>>> getattr(obj, 'x')  # Get attribute value
>>> isinstance(obj, Class)  # Check if obj is instance of Class
>>> issubclass(Child, Parent)  # Check inheritance
```

---

## Practice Challenges

1. Create a class and modify its `__dict__` directly. What happens?
2. Try calling `__init__` manually on an already-created object
3. Create a class that inherits from two classes. Check its MRO
4. Create a `@classmethod` that returns a new instance (factory pattern)
5. Experiment with `__new__` vs `__init__` (hint: `__new__` creates, `__init__` initializes)
