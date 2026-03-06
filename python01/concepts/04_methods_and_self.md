# Methods and `self`: Object Behavior 🎭

## The C Way: Functions with Struct Pointers

In C, to operate on a struct, you pass a pointer to it:

```c
#include <stdio.h>

struct Counter {
    int value;
};

// Functions that operate on Counter
void counter_increment(struct Counter *self) {
    self->value++;
}

void counter_decrement(struct Counter *self) {
    self->value--;
}

int counter_get(struct Counter *self) {
    return self->value;
}

int main(void) {
    struct Counter c = {0};
    counter_increment(&c);
    counter_increment(&c);
    printf("Value: %d\n", counter_get(&c));  // 2
    return 0;
}
```

**Key pattern:** Every function takes a pointer to the struct it operates on.

---

## Python's Methods: Functions Inside Classes

```python
class Counter:
    def __init__(self):
        self.value = 0
    
    def increment(self):
        self.value += 1
    
    def decrement(self):
        self.value -= 1
    
    def get(self):
        return self.value

c = Counter()
c.increment()
c.increment()
print(c.get())  # 2
```

**The magic:** Python automatically passes the instance as the first argument!

---

## What is a Method?

A **method** is a function defined inside a class. When called on an instance, Python automatically passes the instance as the first argument.

```python
class Dog:
    def bark(self):
        print("Woof!")
    
    def greet(self, name):
        print(f"Hello, {name}! *wags tail*")

fido = Dog()
fido.bark()          # Python calls: Dog.bark(fido)
fido.greet("Alice")  # Python calls: Dog.greet(fido, "Alice")
```

---

## The `self` Parameter Explained

### What is `self`?

`self` is the instance the method is called on. It's Python's equivalent to:
- `this` in C++/Java
- The struct pointer pattern in C

```python
class Example:
    def show_self(self):
        print(f"self = {self}")
        print(f"id(self) = {id(self)}")

e = Example()
print(f"e = {e}")
print(f"id(e) = {id(e)}")
e.show_self()  # self will be the same as e!
```

Output:
```
e = <__main__.Example object at 0x7f123...>
id(e) = 139...
self = <__main__.Example object at 0x7f123...>
id(self) = 139...
```

### Why is it Called `self`?

**Convention, not requirement!** You could use any name:

```python
class Weird:
    def method(banana):  # Works, but DON'T DO THIS!
        print(banana)
```

**Always use `self`** - it's the universal Python convention.

---

## Memory Diagram: Method Call

```python
class Person:
    def __init__(self, name):
        self.name = name
    
    def say_hello(self):
        print(f"Hello, I'm {self.name}")

alice = Person("Alice")
alice.say_hello()
```

### Memory Layout:
```
STACK                           HEAP
┌──────────────┐                ┌─────────────────────────┐
│ alice ───────┼───────────────►│ Person instance         │
└──────────────┘                │   name: "Alice"         │
                                │   __class__: Person     │
                                └─────────────────────────┘

When alice.say_hello() is called:

1. Python looks up 'say_hello' on Person class
2. Python creates a "bound method" that pairs:
   - The function: Person.say_hello
   - The instance: alice
3. Python calls Person.say_hello(alice)
4. Inside the method, 'self' refers to alice
```

---

## Method vs Function: The Binding

```python
class Dog:
    def bark(self):
        print("Woof!")

fido = Dog()

# These are equivalent:
fido.bark()       # Method call (Python passes self)
Dog.bark(fido)    # Function call (you pass self manually)
```

### Bound vs Unbound Methods

```python
>>> Dog.bark        # Unbound (just a function)
<function Dog.bark at 0x7f...>

>>> fido.bark       # Bound to fido
<bound method Dog.bark of <__main__.Dog object at 0x7f...>>

>>> fido.bark.__self__   # The bound instance
<__main__.Dog object at 0x7f...>

>>> fido.bark.__func__   # The underlying function
<function Dog.bark at 0x7f...>
```

---

## Accessing Instance Data in Methods

Methods can read and modify the instance's attributes:

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New balance: ${self.balance}")
    
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self.balance}")
    
    def get_balance(self):
        return self.balance

account = BankAccount("Alice", 100)
account.deposit(50)    # Deposited $50. New balance: $150
account.withdraw(30)   # Withdrew $30. New balance: $120
print(account.get_balance())  # 120
```

### Memory After Operations:
```
Before deposit:
┌─────────────────────────┐
│ BankAccount instance    │
│   owner: "Alice"        │
│   balance: 100          │
└─────────────────────────┘

After deposit(50):
┌─────────────────────────┐
│ BankAccount instance    │
│   owner: "Alice"        │
│   balance: 150          │  ← Modified!
└─────────────────────────┘

After withdraw(30):
┌─────────────────────────┐
│ BankAccount instance    │
│   owner: "Alice"        │
│   balance: 120          │  ← Modified again!
└─────────────────────────┘
```

---

## Methods Calling Other Methods

Methods can call other methods using `self`:

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)
    
    def describe(self):
        # Calling other methods via self
        print(f"Rectangle {self.width}x{self.height}")
        print(f"Area: {self.area()}")
        print(f"Perimeter: {self.perimeter()}")

r = Rectangle(10, 5)
r.describe()
```

Output:
```
Rectangle 10x5
Area: 50
Perimeter: 30
```

---

## C vs Python Comparison

### C Pattern
```c
struct Player {
    char *name;
    int health;
    int max_health;
};

void player_take_damage(struct Player *self, int amount) {
    self->health -= amount;
    if (self->health < 0)
        self->health = 0;
}

void player_heal(struct Player *self, int amount) {
    self->health += amount;
    if (self->health > self->max_health)
        self->health = self->max_health;
}

int player_is_alive(struct Player *self) {
    return self->health > 0;
}
```

### Python Equivalent
```python
class Player:
    def __init__(self, name, max_health=100):
        self.name = name
        self.max_health = max_health
        self.health = max_health
    
    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0
    
    def heal(self, amount):
        self.health += amount
        if self.health > self.max_health:
            self.health = self.max_health
    
    def is_alive(self):
        return self.health > 0
```

**Key differences:**
1. No explicit pointer syntax (`->` vs `.`)
2. `self` is passed automatically
3. Methods are inside the class definition
4. No header file / implementation file split

---

## Methods with Multiple Parameters

```python
class Calculator:
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def multiply(self, a, b):
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def power(self, base, exponent):
        result = base ** exponent
        self.history.append(f"{base} ^ {exponent} = {result}")
        return result
    
    def show_history(self):
        for entry in self.history:
            print(entry)

calc = Calculator()
calc.add(5, 3)
calc.multiply(4, 2)
calc.power(2, 10)
calc.show_history()
```

Output:
```
5 + 3 = 8
4 * 2 = 8
2 ^ 10 = 1024
```

---

## Returning `self` for Method Chaining

A common pattern: return `self` to chain method calls:

```python
class StringBuilder:
    def __init__(self):
        self.parts = []
    
    def append(self, text):
        self.parts.append(text)
        return self  # Returns the instance!
    
    def append_line(self, text):
        self.parts.append(text + "\n")
        return self
    
    def build(self):
        return "".join(self.parts)

# Method chaining!
result = (StringBuilder()
    .append("Hello, ")
    .append("World!")
    .append_line("")
    .append("How are you?")
    .build())

print(result)
# Hello, World!
# How are you?
```

---

## Common Mistakes

### Mistake 1: Forgetting `self` Parameter
```python
class Wrong:
    def greet(name):  # Missing self!
        print(f"Hello, {name}")

w = Wrong()
w.greet("Alice")  
# TypeError: greet() takes 1 positional argument but 2 were given
```

### Mistake 2: Not Using `self.` to Access Attributes
```python
class Wrong:
    def __init__(self, value):
        self.value = value
    
    def get_value(self):
        return value  # Wrong! Should be self.value
        # NameError: name 'value' is not defined
```

### Mistake 3: Modifying Without `self.`
```python
class Wrong:
    def __init__(self):
        self.count = 0
    
    def increment(self):
        count += 1  # Wrong! Creates local variable
        # UnboundLocalError: local variable 'count' referenced before assignment
```

---

## REPL Experiments

```python
# 1. Explore bound methods
>>> class Demo:
...     def method(self):
...         return "called"
...
>>> d = Demo()
>>> d.method
<bound method Demo.method of <__main__.Demo object at 0x...>>
>>> Demo.method
<function Demo.method at 0x...>

# 2. Call through class (unbound)
>>> Demo.method(d)
'called'

# 3. Assign method to variable
>>> m = d.method
>>> m()  # Still works! Remembers the instance
'called'

# 4. What's inside a bound method?
>>> m.__self__
<__main__.Demo object at 0x...>
>>> m.__self__ is d
True

# 5. Check if something is a method
>>> import inspect
>>> inspect.ismethod(d.method)
True
>>> inspect.isfunction(Demo.method)
True
```

---

## Key Takeaways

1. **Method** = function defined inside a class
2. **`self`** = first parameter of every method, refers to the instance
3. Python automatically passes the instance as `self`
4. Use `self.attribute` to access/modify instance data
5. Use `self.method()` to call other methods
6. `instance.method()` is equivalent to `Class.method(instance)`
7. **Always name the first parameter `self`** (convention)
8. Return `self` from methods to enable method chaining
9. Forgetting `self` is the #1 beginner mistake!
