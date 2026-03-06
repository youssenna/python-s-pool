# C to Python OOP Cheatsheet 📋

## Quick Reference for 42 Students

---

## Defining a "Class" (Blueprint)

| C | Python |
|---|--------|
| `struct Person { char *name; int age; };` | `class Person:` |

```c
// C
struct Person {
    char *name;
    int age;
};
```

```python
# Python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
```

---

## Creating an Instance

| C | Python |
|---|--------|
| `struct Person p;` (stack) | `p = Person("Alice", 30)` |
| `struct Person *p = malloc(sizeof(struct Person));` (heap) | (automatic) |

```c
// C - Stack
struct Person p;
p.name = "Alice";
p.age = 30;

// C - Heap
struct Person *p = malloc(sizeof(struct Person));
p->name = "Alice";
p->age = 30;
// Don't forget: free(p);
```

```python
# Python - Always heap, automatic cleanup
p = Person("Alice", 30)
# No free() needed!
```

---

## Accessing Attributes

| C | Python |
|---|--------|
| `p.name` (struct) | `p.name` |
| `p->name` (pointer) | `p.name` (same!) |

```c
// C
printf("%s is %d\n", p.name, p.age);     // struct
printf("%s is %d\n", p->name, p->age);   // pointer
```

```python
# Python
print(f"{p.name} is {p.age}")
```

---

## Methods (Functions on Data)

| C | Python |
|---|--------|
| `void person_greet(struct Person *self)` | `def greet(self):` |

```c
// C - Function takes pointer to struct
void person_greet(struct Person *self) {
    printf("Hello, I'm %s\n", self->name);
}

// Call:
person_greet(&p);
```

```python
# Python - Method inside class
class Person:
    def greet(self):
        print(f"Hello, I'm {self.name}")

# Call - Python passes 'self' automatically:
p.greet()
```

---

## Constructor / Initialization

| C | Python |
|---|--------|
| `person_init(struct Person *p, ...)` | `def __init__(self, ...):` |

```c
// C - Manual init function
void person_init(struct Person *self, char *name, int age) {
    self->name = strdup(name);
    self->age = age;
}

struct Person p;
person_init(&p, "Alice", 30);
```

```python
# Python - __init__ called automatically
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person("Alice", 30)  # __init__ is called!
```

---

## Inheritance

| C | Python |
|---|--------|
| Embed struct inside struct | `class Child(Parent):` |

```c
// C - Manual struct embedding
struct Animal {
    char *name;
};

struct Dog {
    struct Animal base;  // "Inherits" Animal
    char *breed;
};

// Access:
struct Dog d;
d.base.name = "Fido";
d.breed = "Labrador";
```

```python
# Python - Natural inheritance
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # Call parent
        self.breed = breed

# Access:
d = Dog("Fido", "Labrador")
print(d.name)   # Direct access!
print(d.breed)
```

---

## Calling Parent Method

| C | Python |
|---|--------|
| Cast pointer, call function | `super().method()` |

```c
// C - Cast and call
void dog_speak(struct Dog *d) {
    // Call parent function
    animal_speak((struct Animal *)d);
    printf("Woof!\n");
}
```

```python
# Python
class Dog(Animal):
    def speak(self):
        super().speak()  # Call parent
        print("Woof!")
```

---

## "Private" Data

| C | Python |
|---|--------|
| Static in .c file (not in header) | `_name` or `__name` |

```c
// C - Hide in .c file, expose only through functions
// In person.c (not in person.h):
struct PersonInternal {
    int _secret_data;
};
```

```python
# Python - Convention (not enforced)
class Person:
    def __init__(self):
        self._protected = "hint: internal"
        self.__private = "name mangled"
```

---

## Getters/Setters

| C | Python |
|---|--------|
| `int person_get_age(struct Person *p)` | `@property` |

```c
// C
int person_get_age(struct Person *p) {
    return p->_age;
}

void person_set_age(struct Person *p, int age) {
    if (age >= 0) {
        p->_age = age;
    }
}
```

```python
# Python
class Person:
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if value >= 0:
            self._age = value
```

---

## Static Functions (No Instance)

| C | Python |
|---|--------|
| Regular function (no struct pointer) | `@staticmethod` |

```c
// C - No struct pointer needed
int math_add(int a, int b) {
    return a + b;
}
```

```python
# Python
class Math:
    @staticmethod
    def add(a, b):
        return a + b

Math.add(1, 2)  # No instance needed
```

---

## "Class-Level" Data

| C | Python |
|---|--------|
| `static` variable in .c file | Class attribute or `@classmethod` |

```c
// C
static int person_count = 0;

struct Person *person_new(char *name) {
    struct Person *p = malloc(sizeof(struct Person));
    p->name = strdup(name);
    person_count++;
    return p;
}

int person_get_count(void) {
    return person_count;
}
```

```python
# Python
class Person:
    count = 0  # Class attribute
    
    def __init__(self, name):
        self.name = name
        Person.count += 1
    
    @classmethod
    def get_count(cls):
        return cls.count
```

---

## Entry Point

| C | Python |
|---|--------|
| `int main(void)` | `if __name__ == "__main__":` |

```c
// C
int main(void) {
    // Program starts here
    return 0;
}
```

```python
# Python
def main():
    # Program logic here
    pass

if __name__ == "__main__":
    main()
```

---

## Error Handling

| C | Python |
|---|--------|
| Return codes, `errno` | Exceptions |

```c
// C
int file_read(const char *path, char *buffer, size_t size) {
    FILE *f = fopen(path, "r");
    if (f == NULL) {
        return -1;  // Error
    }
    // ...
    return 0;  // Success
}

// Usage:
if (file_read("data.txt", buf, 1024) < 0) {
    perror("Error reading file");
}
```

```python
# Python
def file_read(path):
    with open(path) as f:
        return f.read()

# Usage:
try:
    data = file_read("data.txt")
except FileNotFoundError:
    print("Error: File not found")
except IOError as e:
    print(f"Error reading file: {e}")
```

---

## Memory Management

| C | Python |
|---|--------|
| `malloc()` / `free()` | Automatic (garbage collection) |

```c
// C - Manual memory management
struct Person *p = malloc(sizeof(struct Person));
p->name = strdup("Alice");
// ... use p ...
free(p->name);
free(p);
```

```python
# Python - Automatic
p = Person("Alice")
# ... use p ...
# When p is no longer referenced, Python frees it automatically
del p  # Optional - just removes the reference
```

---

## NULL vs None

| C | Python |
|---|--------|
| `NULL` | `None` |
| Check: `if (ptr == NULL)` | Check: `if var is None` |

```c
// C
struct Person *find(int id) {
    // ...
    if (not_found)
        return NULL;
    return person;
}

struct Person *p = find(42);
if (p == NULL) {
    printf("Not found\n");
}
```

```python
# Python
def find(id):
    # ...
    if not_found:
        return None
    return person

p = find(42)
if p is None:
    print("Not found")
```

---

## Quick Syntax Reference

| Concept | C | Python |
|---------|---|--------|
| Define class | `struct Name { ... };` | `class Name:` |
| Create instance | `struct Name var;` or `malloc()` | `var = Name()` |
| Access member | `.` or `->` | `.` |
| Method | `void func(struct Name *self)` | `def func(self):` |
| Constructor | Manual init function | `__init__(self, ...)` |
| Inheritance | Embed struct | `class Child(Parent):` |
| Call parent | Cast pointer | `super().method()` |
| Private | Hide in .c | `_` or `__` prefix |
| Static function | No struct param | `@staticmethod` |
| Class method | N/A | `@classmethod` |
| None/Null | `NULL` | `None` |

---

## Memory Model Comparison

```
C Memory:                          Python Memory:
┌──────────────────┐               ┌──────────────────┐
│      STACK       │               │  EVERYTHING IS   │
│  (local vars,    │               │   ON THE HEAP    │
│   structs)       │               │                  │
├──────────────────┤               │  Garbage         │
│      HEAP        │               │  Collector       │
│  (malloc'd data) │               │  handles cleanup │
├──────────────────┤               │                  │
│   DATA/BSS       │               │  References      │
│  (global/static) │               │  (like pointers) │
├──────────────────┤               │  point to objects│
│      CODE        │               └──────────────────┘
└──────────────────┘

C: You manage memory manually
Python: Automatic garbage collection
```

---

## Remember!

1. **No malloc/free** - Python handles memory
2. **No pointers** - Everything is a reference
3. **No header files** - Just import modules
4. **No compilation** - Interpreted (but can compile to bytecode)
5. **Self is explicit** - Always include `self` as first parameter
6. **Indentation matters** - It's the syntax!
