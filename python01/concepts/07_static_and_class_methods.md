# Static and Class Methods: Beyond Instance Methods 🔧

## Three Types of Methods

Python has three types of methods:

| Type | Decorator | First Parameter | Can Access |
|------|-----------|-----------------|------------|
| Instance method | (none) | `self` (instance) | Instance + class data |
| Class method | `@classmethod` | `cls` (class) | Class data only |
| Static method | `@staticmethod` | (none) | Nothing automatically |

---

## Instance Methods (Review)

Instance methods are what you've been using:

```python
class Dog:
    def __init__(self, name):
        self.name = name
    
    def bark(self):  # Instance method
        return f"{self.name} says Woof!"

fido = Dog("Fido")
fido.bark()  # Python passes fido as 'self'
```

**Key:** They operate on a specific instance and have access to `self`.

---

## Static Methods: @staticmethod

A **static method** is just a regular function that happens to live inside a class. It doesn't get `self` or `cls` - it's completely independent.

```python
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b
    
    @staticmethod
    def is_even(n):
        return n % 2 == 0

# Call without creating an instance!
print(MathUtils.add(5, 3))       # 8
print(MathUtils.multiply(4, 2))  # 8
print(MathUtils.is_even(10))     # True

# Can also call on an instance (but why would you?)
utils = MathUtils()
print(utils.add(5, 3))           # 8
```

### C Comparison

Static methods are like functions in C that don't need a struct pointer:

```c
// C - functions that don't need struct pointer
int math_add(int a, int b) {
    return a + b;
}

int math_multiply(int a, int b) {
    return a * b;
}

// Usage - no struct needed
int result = math_add(5, 3);
```

```python
# Python equivalent
class Math:
    @staticmethod
    def add(a, b):
        return a + b

# Usage - no instance needed
result = Math.add(5, 3)
```

### When to Use Static Methods

Use static methods when:
1. The method doesn't need instance or class data
2. You want to logically group related utility functions
3. The method could be a module-level function, but belongs conceptually to the class

```python
class StringUtils:
    @staticmethod
    def is_palindrome(s):
        s = s.lower().replace(" ", "")
        return s == s[::-1]
    
    @staticmethod
    def count_vowels(s):
        return sum(1 for c in s.lower() if c in 'aeiou')
    
    @staticmethod
    def capitalize_words(s):
        return ' '.join(word.capitalize() for word in s.split())

print(StringUtils.is_palindrome("A man a plan a canal Panama"))  # True
print(StringUtils.count_vowels("Hello World"))  # 3
print(StringUtils.capitalize_words("hello world"))  # "Hello World"
```

---

## Class Methods: @classmethod

A **class method** receives the class itself as the first argument (`cls`), not an instance.

```python
class Dog:
    species = "Canis familiaris"  # Class attribute
    count = 0                      # Track number of dogs
    
    def __init__(self, name):
        self.name = name
        Dog.count += 1
    
    @classmethod
    def get_species(cls):
        return cls.species
    
    @classmethod
    def get_count(cls):
        return f"There are {cls.count} dogs"

# Call on the class - no instance needed!
print(Dog.get_species())  # "Canis familiaris"
print(Dog.get_count())    # "There are 0 dogs"

fido = Dog("Fido")
rex = Dog("Rex")

print(Dog.get_count())    # "There are 2 dogs"

# Can also call on an instance
print(fido.get_species()) # "Canis familiaris"
```

### Memory Diagram

```
CLASS (shared)                      INSTANCES
┌─────────────────────────┐         ┌──────────────┐
│ class Dog               │         │ fido         │
│   species: "Canis..."   │ ◄───────│ name: "Fido" │
│   count: 2              │         └──────────────┘
│                         │         ┌──────────────┐
│   @classmethod          │ ◄───────│ rex          │
│   get_species(cls) ─────┼─┐       │ name: "Rex"  │
│   get_count(cls)        │ │       └──────────────┘
└─────────────────────────┘ │
                            │
When called: cls points ────┘ to the class itself
```

---

## Factory Methods: Common @classmethod Pattern

Class methods are often used as **alternative constructors** (factory methods):

```python
class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day
    
    def __repr__(self):
        return f"Date({self.year}, {self.month}, {self.day})"
    
    @classmethod
    def from_string(cls, date_string):
        """Create Date from 'YYYY-MM-DD' format"""
        year, month, day = map(int, date_string.split('-'))
        return cls(year, month, day)  # cls is Date
    
    @classmethod
    def today(cls):
        """Create Date for today"""
        from datetime import date
        today = date.today()
        return cls(today.year, today.month, today.day)
    
    @classmethod
    def from_timestamp(cls, timestamp):
        """Create Date from Unix timestamp"""
        from datetime import datetime
        dt = datetime.fromtimestamp(timestamp)
        return cls(dt.year, dt.month, dt.day)

# Multiple ways to create a Date!
d1 = Date(2024, 1, 15)
d2 = Date.from_string("2024-01-15")
d3 = Date.today()
d4 = Date.from_timestamp(1705312800)

print(d1)  # Date(2024, 1, 15)
print(d2)  # Date(2024, 1, 15)
```

### Why Use `cls` Instead of `Date`?

```python
class Date:
    @classmethod
    def from_string(cls, date_string):
        year, month, day = map(int, date_string.split('-'))
        return cls(year, month, day)  # Use cls, not Date!

class BetterDate(Date):
    """Extended Date with more features"""
    def is_weekend(self):
        from datetime import date
        d = date(self.year, self.month, self.day)
        return d.weekday() >= 5

# If we used Date instead of cls:
# BetterDate.from_string("2024-01-15") would return a Date!

# With cls, it correctly returns BetterDate:
bd = BetterDate.from_string("2024-01-15")
print(type(bd))      # <class 'BetterDate'>
print(bd.is_weekend())  # Works!
```

---

## @staticmethod vs @classmethod

```python
class Demo:
    class_data = "I'm shared"
    
    def __init__(self):
        self.instance_data = "I'm unique"
    
    def instance_method(self):
        # Can access EVERYTHING
        print(f"Instance: {self.instance_data}")
        print(f"Class: {self.class_data}")
        print(f"Class via self: {self.__class__.class_data}")
    
    @classmethod
    def class_method(cls):
        # Can access class data, NOT instance data
        print(f"Class: {cls.class_data}")
        # print(self.instance_data)  # ERROR! No 'self'
    
    @staticmethod
    def static_method():
        # Can't access anything automatically
        print("I'm just a function in a class")
        # Need to use class name explicitly:
        print(f"Class (explicit): {Demo.class_data}")

d = Demo()
d.instance_method()
d.class_method()
d.static_method()
```

### Decision Flowchart

```
Do you need instance data (self.attribute)?
├── YES → Use instance method
└── NO
    ├── Do you need class data (cls.attribute)?
    │   ├── YES → Use @classmethod
    │   └── NO → Use @staticmethod
    └── Are you creating alternative constructors?
        └── YES → Use @classmethod
```

---

## C Comparison

```c
// C pattern for class-level operations
struct Counter {
    int value;
};

// Instance-level data
static int counter_total = 0;  // "Class variable"

// "Instance method" - needs instance
void counter_increment(struct Counter *self) {
    self->value++;
    counter_total++;
}

// "Class method" - operates on class-level data
int counter_get_total(void) {  // No instance needed
    return counter_total;
}

// "Static method" - pure function, no state
int counter_add(int a, int b) {  // No instance, no class data
    return a + b;
}
```

```python
# Python equivalent
class Counter:
    total = 0  # Class variable
    
    def __init__(self):
        self.value = 0
    
    def increment(self):  # Instance method
        self.value += 1
        Counter.total += 1
    
    @classmethod
    def get_total(cls):  # Class method
        return cls.total
    
    @staticmethod
    def add(a, b):  # Static method
        return a + b
```

---

## Real-World Examples

### Example 1: Configuration Class

```python
class Config:
    _instance = None
    _settings = {}
    
    @classmethod
    def load(cls, filename):
        """Load configuration from file"""
        import json
        with open(filename) as f:
            cls._settings = json.load(f)
    
    @classmethod
    def get(cls, key, default=None):
        """Get a configuration value"""
        return cls._settings.get(key, default)
    
    @classmethod
    def set(cls, key, value):
        """Set a configuration value"""
        cls._settings[key] = value

# Usage - no instance needed!
Config.load("config.json")
db_host = Config.get("database_host", "localhost")
Config.set("debug", True)
```

### Example 2: Validation Utilities

```python
class Validator:
    @staticmethod
    def is_email(text):
        import re
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return bool(re.match(pattern, text))
    
    @staticmethod
    def is_phone(text):
        import re
        pattern = r'^\+?[\d\s-]{10,}$'
        return bool(re.match(pattern, text))
    
    @staticmethod
    def is_url(text):
        return text.startswith(('http://', 'https://'))

# Usage
print(Validator.is_email("test@example.com"))  # True
print(Validator.is_phone("+1 555-1234"))       # True
print(Validator.is_url("https://google.com"))  # True
```

### Example 3: Factory with Inheritance

```python
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        raise NotImplementedError
    
    @classmethod
    def from_dict(cls, data):
        return cls(data['name'])

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

# Factory method respects inheritance
dog = Dog.from_dict({'name': 'Fido'})
cat = Cat.from_dict({'name': 'Whiskers'})

print(type(dog))        # <class 'Dog'>
print(dog.speak())      # Woof!
print(type(cat))        # <class 'Cat'>
print(cat.speak())      # Meow!
```

---

## REPL Experiments

```python
# 1. Explore the different method types
>>> class Demo:
...     @staticmethod
...     def static():
...         return "static"
...     @classmethod
...     def class_m(cls):
...         return f"classmethod: {cls}"
...     def instance(self):
...         return f"instance: {self}"
...
>>> Demo.static
<function Demo.static at 0x...>
>>> Demo.class_m
<bound method Demo.class_m of <class '__main__.Demo'>>
>>> Demo.instance
<function Demo.instance at 0x...>

# 2. What does cls receive?
>>> class Test:
...     @classmethod
...     def show_cls(cls):
...         print(f"cls = {cls}")
...         print(f"cls.__name__ = {cls.__name__}")
...
>>> Test.show_cls()
cls = <class '__main__.Test'>
cls.__name__ = Test

# 3. Inheritance with classmethods
>>> class Parent:
...     @classmethod
...     def create(cls):
...         return cls()
...
>>> class Child(Parent):
...     pass
...
>>> obj = Child.create()
>>> type(obj)
<class '__main__.Child'>  # Returns Child, not Parent!

# 4. Static methods are just functions
>>> class Math:
...     @staticmethod
...     def add(a, b):
...         return a + b
...
>>> Math.add
<function Math.add at 0x...>
>>> f = Math.add  # Can assign to variable
>>> f(1, 2)
3
```

---

## Common Mistakes

### Mistake 1: Using `self` in @staticmethod

```python
class Wrong:
    @staticmethod
    def method(self):  # self won't be passed!
        print(self)

Wrong.method()
# TypeError: method() missing 1 required positional argument: 'self'
```

### Mistake 2: Using `cls` in @staticmethod

```python
class Wrong:
    data = "hello"
    
    @staticmethod
    def method():
        print(cls.data)  # NameError: 'cls' is not defined

# Should be @classmethod if you need cls
```

### Mistake 3: Forgetting `cls` in @classmethod

```python
class Wrong:
    @classmethod
    def method():  # Missing cls!
        pass

Wrong.method()
# TypeError: method() takes 0 positional arguments but 1 was given
```

---

## Summary Table

| Feature | Instance Method | Class Method | Static Method |
|---------|----------------|--------------|---------------|
| Decorator | None | `@classmethod` | `@staticmethod` |
| First param | `self` | `cls` | None |
| Can access instance | ✅ | ❌ | ❌ |
| Can access class | ✅ | ✅ | ❌ (explicitly) |
| Called on instance | ✅ | ✅ | ✅ |
| Called on class | ❌ | ✅ | ✅ |
| Use case | Normal operations | Factory methods | Utility functions |

---

## Key Takeaways

1. **Instance methods** (`self`) - for operations on individual objects
2. **Class methods** (`@classmethod`, `cls`) - for operations on the class itself
3. **Static methods** (`@staticmethod`) - for utility functions grouped in a class
4. Use `@classmethod` for **factory methods** (alternative constructors)
5. Use `cls` (not class name) to support inheritance properly
6. `@staticmethod` is like a regular function inside a class
7. Choose based on what data you need access to
