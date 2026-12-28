# Python Functions: Complete Fundamentals

## 1. What is a Function?

A **function** is a reusable block of code that performs a specific task. Think of it as a mini-program you can call whenever needed.

```python
def greet():
    print("Hello, world!")

greet()  # Hello, world!
```

**Why functions matter:**
- **Reusability** — write once, call many times
- **Modularity** — break complex problems into small pieces
- **Readability** — descriptive names explain intent
- **Testability** — isolate and test small units
- **DRY principle** — Don't Repeat Yourself

---

## 2. Defining and Calling

```python
def function_name(parameters):
    """Optional docstring"""
    # body
    return value  # optional
```

- `def` keyword starts the definition
- **Parameters** are variables in the definition; **arguments** are values passed when calling
- The body is indented (4 spaces convention)
- `return` exits the function and sends back a value (or `None` if omitted)

```python
def add(a, b):
    return a + b

result = add(3, 5)   # 8
```

---

## 3. Parameters and Arguments

### Positional arguments
Matched by order.

```python
def describe(name, age):
    print(f"{name} is {age}")

describe("Alice", 30)
```

### Keyword arguments
Matched by name — order doesn't matter.

```python
describe(age=30, name="Alice")
```

### Default parameters
Used when no argument is provided.

```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}")

greet("Bob")                 # Hello, Bob
greet("Bob", "Hi")           # Hi, Bob
```

⚠️ **Rule:** Default parameters must come **after** non-default ones.

```python
def bad(a=1, b):   # SyntaxError
    pass
```

⚠️ **Mutable default trap:**

```python
def append_item(item, lst=[]):   # BAD
    lst.append(item)
    return lst

append_item(1)  # [1]
append_item(2)  # [1, 2]  ← shared list!

# Correct:
def append_item(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst
```

### `*args` — variable positional arguments
Collects extra positional arguments into a **tuple**.

```python
def sum_all(*numbers):
    return sum(numbers)

sum_all(1, 2, 3, 4)   # 10
```

### `**kwargs` — variable keyword arguments
Collects extra keyword arguments into a **dictionary**.

```python
def show_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

show_info(name="Alice", age=30)
```

### Parameter order rule

```python
def func(pos1, pos2, default=0, *args, kw_only=1, **kwargs):
    ...
```

Order: **positional → default → `*args` → keyword-only → `**kwargs`**

### Keyword-only arguments (Python 3+)

```python
def connect(host, *, port=8080, timeout=5):
    print(host, port, timeout)

connect("example.com", port=443)   # OK
connect("example.com", 443)        # TypeError
```

The `*` marks everything after it as keyword-only.

---

## 4. Return Values

- `return` sends a value back and **immediately exits** the function
- No `return` → returns `None`
- `return` with no value → returns `None`
- Multiple values are returned as a **tuple**

```python
def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([3, 1, 5, 2])
```

```python
def check(x):
    if x < 0:
        return "negative"
    return "non-negative"
```

---

## 5. Scope and Lifetime

### Local vs Global

```python
x = 10          # global

def f():
    x = 5       # local — shadows global
    print(x)    # 5

f()
print(x)        # 10
```

### The `global` and `nonlocal` keywords

```python
counter = 0

def increment():
    global counter
    counter += 1

increment()
print(counter)  # 1
```

```python
def outer():
    count = 0
    def inner():
        nonlocal count
        count += 1
        return count
    return inner

c = outer()
print(c(), c(), c())   # 1 2 3
```

### LEGB rule (name resolution order)

Python looks up names in this order:

1. **L**ocal — inside the current function
2. **E**nclosing — enclosing function scopes
3. **G**lobal — module level
4. **B**uilt-in — `len`, `print`, etc.

```python
x = "global"

def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(x)       # local
    inner()

outer()
```

---

## 6. Functions are First-Class Objects

In Python, functions are objects — you can assign them, pass them, and return them.

```python
def shout(text):
    return text.upper()

def whisper(text):
    return text.lower()

def speak(text, style):
    return style(text)

speak("Hello", shout)     # "HELLO"
speak("Hello", whisper)   # "hello"
```

### Higher-order functions
Functions that take or return other functions.

```python
def make_multiplier(n):
    def multiply(x):
        return x * n
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5), triple(5))   # 10 15
```

---

## 7. Lambda Functions

Anonymous, single-expression functions.

```python
square = lambda x: x ** 2
square(4)   # 16
```

Common with `map`, `filter`, `sorted`:

```python
nums = [1, 2, 3, 4]
list(map(lambda x: x * 2, nums))          # [2, 4, 6, 8]
list(filter(lambda x: x % 2 == 0, nums))  # [2, 4]
sorted(["banana", "kiwi", "apple"], key=lambda s: len(s))
```

**When to use lambda:** short, throwaway operations. For anything complex, use `def`.

---

## 8. Docstrings

```python
def divide(a, b):
    """Return a divided by b.

    Args:
        a (float): Numerator.
        b (float): Denominator.

    Returns:
        float: The quotient.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    return a / b
```

Access with `divide.__doc__` or `help(divide)`.

---

## 9. Recursion

A function that calls itself. Needs a **base case** to stop.

```python
def factorial(n):
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)

factorial(5)   # 120
```

Python has a default recursion limit (~1000). Use `sys.setrecursionlimit()` if needed, but deep recursion is usually better solved iteratively.

---

## 10. Common Built-in Functions for Working with Functions

| Function | Purpose |
|----------|---------|
| `map(f, iterable)` | Apply `f` to each item |
| `filter(f, iterable)` | Keep items where `f` is truthy |
| `sorted(iterable, key=f)` | Sort using key function |
| `reduce(f, iterable)` | Fold (from `functools`) |
| `functools.partial(f, ...)` | Pre-fill arguments |
| `functools.lru_cache` | Memoize results |

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

fib(50)   # fast thanks to caching
```

---

## 11. Decorators (Quick Overview)

A decorator is a function that wraps another function to add behavior.

```python
def timer(func):
    import time
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.time() - start:.4f}s")
        return result
    return wrapper

@timer
def slow():
    import time
    time.sleep(1)

slow()
```

`@timer` is equivalent to `slow = timer(slow)`. Decorators rely on functions being first-class objects.

---

## 12. Type Hints (Modern Practice)

```python
def add(a: int, b: int) -> int:
    return a + b

def greet(name: str = "World") -> str:
    return f"Hello, {name}"
```

Hints are documentation and tooling aids — Python does not enforce them at runtime.

---

## 13. Practical Examples

### Example 1: Input validation

```python
def get_positive_int(prompt="Enter a positive integer: "):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Must be positive.")
        except ValueError:
            print("Not a number.")
```

### Example 2: Function composition

```python
def compose(f, g):
    return lambda x: f(g(x))

double = lambda x: x * 2
increment = lambda x: x + 1

h = compose(double, increment)
h(3)   # 8  (double(4))
```

### Example 3: Count words

```python
def word_count(text: str) -> dict[str, int]:
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?")
        counts[word] = counts.get(word, 0) + 1
    return counts

word_count("The cat and the dog.")
# {'the': 2, 'cat': 1, 'and': 1, 'dog': 1}
```

---

## 14. Key Takeaways

| Concept | Summary |
|---------|---------|
| `def` | Defines a function |
| Parameters | Positional, keyword, default, `*args`, `**kwargs`, keyword-only |
| `return` | Sends a value back; exits immediately; multiple values → tuple |
| Scope | LEGB rule; `global` / `nonlocal` to modify outer names |
| First-class | Functions can be passed, returned, assigned |
| `lambda` | Anonymous single-expression function |
| Decorators | Wrap functions to extend behavior |
| Default trap | Never use mutable defaults; use `None` |
| Recursion | Needs a base case |

---
