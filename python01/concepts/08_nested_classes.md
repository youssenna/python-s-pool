# Nested Classes: Classes Within Classes 🎭

## What are Nested Classes?

A **nested class** (or inner class) is a class defined inside another class. The outer class contains the inner class as an attribute.

```python
class Outer:
    class Inner:
        def greet(self):
            return "Hello from Inner!"

# Access the inner class through the outer class
print(Outer.Inner)  # <class '__main__.Outer.Inner'>

# Create an instance of the inner class
inner_obj = Outer.Inner()
print(inner_obj.greet())  # "Hello from Inner!"
```

---

## Memory Diagram

```
CLASS NAMESPACE
┌─────────────────────────────────────┐
│ class Outer                         │
│                                     │
│   Inner ────────► ┌───────────────┐ │
│                   │ class Inner   │ │
│                   │   greet()     │ │
│                   └───────────────┘ │
│                                     │
│   (other attributes/methods)        │
└─────────────────────────────────────┘

INSTANCES
┌───────────────────┐    ┌───────────────────┐
│ Outer instance    │    │ Inner instance    │
│                   │    │   (no reference   │
│                   │    │    to Outer!)     │
└───────────────────┘    └───────────────────┘
        │                        │
  Created with:            Created with:
    Outer()                 Outer.Inner()
```

---

## Important: Inner Class Doesn't Have Access to Outer

Unlike some languages (like Java), Python's inner classes don't automatically have access to the outer class:

```python
class Outer:
    outer_value = 42
    
    class Inner:
        def get_outer_value(self):
            # This WON'T work:
            # return outer_value  # NameError!
            
            # Must reference explicitly:
            return Outer.outer_value

inner = Outer.Inner()
print(inner.get_outer_value())  # 42
```

---

## C Comparison: Nested Structs

In C, you can define nested structs:

```c
struct Outer {
    int outer_value;
    
    struct Inner {
        int inner_value;
    } inner;  // Instance of Inner inside Outer
};

int main(void) {
    struct Outer o;
    o.outer_value = 10;
    o.inner.inner_value = 20;
    return 0;
}
```

**Key difference:** In C, the inner struct is embedded in the outer struct. In Python, they're separate - you just access the class definition through the outer class.

---

## Common Use Cases

### Use Case 1: Logical Grouping

Group related classes together for organization:

```python
class Database:
    class Connection:
        def __init__(self, host, port):
            self.host = host
            self.port = port
        
        def connect(self):
            return f"Connected to {self.host}:{self.port}"
    
    class Query:
        def __init__(self, sql):
            self.sql = sql
        
        def execute(self):
            return f"Executing: {self.sql}"
    
    class Transaction:
        def __init__(self):
            self.commands = []
        
        def add(self, command):
            self.commands.append(command)
        
        def commit(self):
            return f"Committed {len(self.commands)} commands"

# Usage
conn = Database.Connection("localhost", 5432)
print(conn.connect())

query = Database.Query("SELECT * FROM users")
print(query.execute())

tx = Database.Transaction()
tx.add("INSERT INTO users VALUES (1, 'Alice')")
tx.add("UPDATE users SET name='Bob' WHERE id=1")
print(tx.commit())
```

### Use Case 2: Implementation Details

Hide helper classes that are only used internally:

```python
class LinkedList:
    class Node:
        """Internal node class - not meant for external use"""
        def __init__(self, data):
            self.data = data
            self.next = None
    
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = LinkedList.Node(data)  # Use inner class
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
    
    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements

# Users only interact with LinkedList, not Node
lst = LinkedList()
lst.append(1)
lst.append(2)
lst.append(3)
print(lst.display())  # [1, 2, 3]

# Node is still accessible, but clearly internal
print(LinkedList.Node)  # <class '__main__.LinkedList.Node'>
```

### Use Case 3: Builder Pattern

```python
class Pizza:
    def __init__(self, size, cheese, toppings):
        self.size = size
        self.cheese = cheese
        self.toppings = toppings
    
    def __repr__(self):
        return f"Pizza({self.size}, cheese={self.cheese}, toppings={self.toppings})"
    
    class Builder:
        def __init__(self):
            self._size = "medium"
            self._cheese = True
            self._toppings = []
        
        def size(self, size):
            self._size = size
            return self
        
        def no_cheese(self):
            self._cheese = False
            return self
        
        def add_topping(self, topping):
            self._toppings.append(topping)
            return self
        
        def build(self):
            return Pizza(self._size, self._cheese, self._toppings)

# Fluent interface with builder
pizza = (Pizza.Builder()
    .size("large")
    .add_topping("pepperoni")
    .add_topping("mushrooms")
    .build())

print(pizza)  # Pizza(large, cheese=True, toppings=['pepperoni', 'mushrooms'])
```

### Use Case 4: State/Strategy Pattern

```python
class TrafficLight:
    class Red:
        @staticmethod
        def action():
            return "STOP"
        
        @staticmethod
        def next():
            return TrafficLight.Green
    
    class Yellow:
        @staticmethod
        def action():
            return "SLOW DOWN"
        
        @staticmethod
        def next():
            return TrafficLight.Red
    
    class Green:
        @staticmethod
        def action():
            return "GO"
        
        @staticmethod
        def next():
            return TrafficLight.Yellow
    
    def __init__(self):
        self.state = TrafficLight.Red
    
    def action(self):
        return self.state.action()
    
    def change(self):
        self.state = self.state.next()

light = TrafficLight()
for _ in range(5):
    print(light.action())
    light.change()
# STOP → GO → SLOW DOWN → STOP → GO
```

---

## Multiple Levels of Nesting

You can nest classes multiple levels deep (though it's rarely needed):

```python
class Level1:
    class Level2:
        class Level3:
            def hello(self):
                return "Hello from level 3!"

# Access deeply nested class
obj = Level1.Level2.Level3()
print(obj.hello())  # "Hello from level 3!"
print(Level1.Level2.Level3)  # <class '__main__.Level1.Level2.Level3'>
```

---

## Passing Outer Instance to Inner

If the inner class needs access to the outer instance, you must pass it explicitly:

```python
class Outer:
    def __init__(self, value):
        self.value = value
    
    class Inner:
        def __init__(self, outer_instance):
            self.outer = outer_instance
        
        def get_outer_value(self):
            return self.outer.value
    
    def create_inner(self):
        return Outer.Inner(self)  # Pass self to inner class

outer = Outer(42)
inner = outer.create_inner()
print(inner.get_outer_value())  # 42
```

---

## Alternatives to Nested Classes

### Alternative 1: Module-Level Classes

```python
# Instead of nesting, define at module level
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = Node(data)
        # ...
```

### Alternative 2: Private Module-Level Class

```python
class _Node:  # Underscore indicates "private"
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = _Node(data)
        # ...
```

### When to Use Nested vs Module-Level

| Use Nested Classes When | Use Module-Level When |
|------------------------|----------------------|
| Class is only used by outer class | Class is used by multiple classes |
| Logical grouping is important | Class has its own identity |
| You want clear namespace | You need inheritance from the class |
| Implementing patterns (Builder) | Testing the class independently |

---

## REPL Experiments

```python
# 1. Access nested class
>>> class Container:
...     class Item:
...         pass
...
>>> Container.Item
<class '__main__.Container.Item'>
>>> Container.Item()
<__main__.Container.Item object at 0x...>

# 2. Check __qualname__ (qualified name)
>>> Container.Item.__qualname__
'Container.Item'
>>> Container.Item.__name__
'Item'

# 3. Nested class is just an attribute
>>> 'Item' in dir(Container)
True
>>> Container.__dict__['Item']
<class '__main__.Container.Item'>

# 4. Outer instance doesn't contain Inner
>>> c = Container()
>>> c.Item
<class '__main__.Container.Item'>  # Accessed via class lookup
>>> 'Item' in c.__dict__
False  # Not in instance dict

# 5. Create inner with reference to outer
>>> class Outer:
...     def __init__(self, name):
...         self.name = name
...     class Inner:
...         def __init__(self, outer):
...             self.outer = outer
...         def greet(self):
...             return f"Hello from {self.outer.name}"
...
>>> o = Outer("test")
>>> i = Outer.Inner(o)
>>> i.greet()
'Hello from test'
```

---

## Common Patterns

### Pattern 1: Exception Classes

```python
class Parser:
    class ParseError(Exception):
        """Raised when parsing fails"""
        pass
    
    class TokenError(ParseError):
        """Raised for invalid tokens"""
        pass
    
    def parse(self, text):
        if not text:
            raise Parser.ParseError("Empty input")
        if text[0].isdigit():
            raise Parser.TokenError("Cannot start with digit")
        return f"Parsed: {text}"

try:
    Parser().parse("")
except Parser.ParseError as e:
    print(f"Error: {e}")
```

### Pattern 2: Iterator Class

```python
class Range:
    def __init__(self, start, end):
        self.start = start
        self.end = end
    
    def __iter__(self):
        return Range.Iterator(self.start, self.end)
    
    class Iterator:
        def __init__(self, current, end):
            self.current = current
            self.end = end
        
        def __next__(self):
            if self.current >= self.end:
                raise StopIteration
            value = self.current
            self.current += 1
            return value
        
        def __iter__(self):
            return self

# Usage
for i in Range(1, 5):
    print(i)  # 1, 2, 3, 4
```

---

## Key Takeaways

1. **Nested classes** are classes defined inside other classes
2. Access via `OuterClass.InnerClass`
3. **No automatic access** to outer class (unlike Java)
4. Use for **logical grouping** and **implementation hiding**
5. Pass outer instance explicitly if inner needs it
6. Consider **module-level classes** as an alternative
7. Common patterns: Builder, Iterator, Exceptions, State
8. `__qualname__` shows the full nested path
