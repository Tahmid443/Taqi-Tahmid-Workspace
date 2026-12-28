# Python `*args` and `**kwargs`: Complete Fundamentals

## 1. What Are They?

`*args` and `**kwargs` are **parameter-collection mechanisms** that let a function accept a **variable number of arguments**.

- `*args` → collects extra **positional** arguments into a **tuple**
- `**kwargs` → collects extra **keyword** arguments into a **dict**

The names `args` and `kwargs` are **conventions** — only the `*` and `**` matter. But use them: every Python developer expects them.

```python
def demo(*args, **kwargs):
    print("args:", args)
    print("kwargs:", kwargs)

demo(1, 2, 3, name="Alice", age=30)
# args: (1, 2, 3)
# kwargs: {'name': 'Alice', 'age': 30}
```

---

## 2. The Two Stars — What They Actually Mean

There are **two contexts** where `*` and `**` appear, and they do opposite things:

| Context | `*` | `**` |
|---------|-----|------|
| **In a function definition** (parameter) | **Collect** positional args into a tuple | **Collect** keyword args into a dict |
| **In a function call** (argument) | **Unpack** an iterable into positional args | **Unpack** a mapping into keyword args |

This distinction is the #1 source of confusion. Learn it cold:

```python
# COLLECT (definition)
def f(*args, **kwargs): ...

# UNPACK (call)
f(*[1, 2, 3], **{"a": 1})
```

---

## 3. `*args` — Variable Positional Arguments

### Basic usage

```python
def sum_all(*numbers):
    return sum(numbers)

sum_all(1, 2, 3, 4)   # 10
sum_all()             # 0
```

Inside the function, `numbers` is a **tuple**:

```python
def show(*args):
    print(type(args), args)

show(1, "two", 3.0)   # <class 'tuple'> (1, 'two', 3.0)
```

### With fixed parameters before it

```python
def greet(greeting, *names):
    for name in names:
        print(f"{greeting}, {name}!")

greet("Hello", "Alice", "Bob", "Carol")
# Hello, Alice!
# Hello, Bob!
# Hello, Carol!
```

The first positional argument binds to `greeting`; the rest go into `names`.

### `*args` is always a tuple

You can't pass a keyword argument into `*args`:

```python
def f(*args):
    print(args)

f(1, 2, x=3)   # TypeError: f() got an unexpected keyword argument 'x'
```

### Empty case

```python
def f(*args):
    print(args)

f()   # ()
```

---

## 4. `**kwargs` — Variable Keyword Arguments

### Basic usage

```python
def show_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

show_info(name="Alice", age=30, city="NY")
# name: Alice
# age: 30
# city: NY
```

Inside the function, `info` is a **dict**:

```python
def f(**kwargs):
    print(type(kwargs), kwargs)

f(a=1, b=2)   # <class 'dict'> {'a': 1, 'b': 2}
```

### With fixed parameters before it

```python
def create_user(username, **profile):
    print(f"Creating {username} with {profile}")

create_user("alice", age=30, role="admin")
# Creating alice with {'age': 30, 'role': 'admin'}
```

### `**kwargs` only accepts valid identifiers as keys

```python
f(1=2)        # SyntaxError — keys must be identifiers
f(**{1: 2})   # TypeError — keys must be strings
```

### Empty case

```python
def f(**kwargs):
    print(kwargs)

f()   # {}
```

---

## 5. Combining `*args` and `**kwargs`

### The canonical pattern

```python
def demo(a, b, *args, **kwargs):
    print(f"a={a}, b={b}")
    print(f"args={args}")
    print(f"kwargs={kwargs}")

demo(1, 2, 3, 4, x=10, y=20)
# a=1, b=2
# args=(3, 4)
# kwargs={'x': 10, 'y': 20}
```

### Parameter ordering rule (memorize this)

```
positional → default → *args → keyword-only → **kwargs
```

```python
def full(pos1, pos2, default=0, *args, kw_only=1, **kwargs):
    ...
```

Violations raise `SyntaxError`:

```python
def bad(a=1, b): pass          # SyntaxError: non-default follows default
def bad(*args, a): pass        # OK actually — a becomes keyword-only
def bad(**kwargs, *args): pass # SyntaxError: **kwargs must be last
```

### Keyword-only arguments with a bare `*`

You can use `*` alone to force keyword-only parameters — no `*args` collection:

```python
def connect(host, *, port=8080, timeout=5):
    print(host, port, timeout)

connect("example.com", port=443)   # OK
connect("example.com", 443)        # TypeError — 443 is not keyword
```

### `*args` + keyword-only together

```python
def f(*args, sep=",", end="\n"):
    print(sep.join(map(str, args)), end=end)

f(1, 2, 3, sep=" | ")   # 1 | 2 | 3
```

Here `args` collects positionals and `sep`/`end` are keyword-only.

### The full matrix

```python
def everything(a, b=2, *args, c, d=4, **kwargs):
    return (a, b, args, c, d, kwargs)

everything(1, 2, 3, 4, c=5, x=6)
# (1, 2, (3, 4), 5, 4, {'x': 6})
```

---

## 6. Unpacking at the Call Site

This is the other half of the story. `*` and `**` in a **call** expand containers into arguments.

### Unpacking with `*`

```python
def add(a, b, c):
    return a + b + c

nums = [1, 2, 3]
add(*nums)          # 6 — same as add(1, 2, 3)
add(*(1, 2, 3))     # 6
add(*{1, 2, 3})     # 6 (set order not guaranteed — careful)
add(*"abc")         # TypeError? no — 'a'+'b'+'c' = 'abc'
```

### Unpacking with `**`

```python
def describe(name, age):
    return f"{name} is {age}"

data = {"name": "Alice", "age": 30}
describe(**data)    # "Alice is 30"
```

### Unpacking both

```python
def f(a, b, c, d):
    return a + b + c + d

f(*[1, 2], **{"c": 3, "d": 4})   # 10
```

### Multiple unpackings in one call

```python
def f(*args, **kwargs):
    print(args, kwargs)

f(*[1, 2], *[3, 4], **{"a": 1}, **{"b": 2})
# (1, 2, 3, 4) {'a': 1, 'b': 2}
```

### Unpacking into a call with fixed params

```python
def f(a, b, c=0):
    return a, b, c

f(*[1, 2])              # (1, 2, 0)
f(1, *[2, 3])           # (1, 2, 3)
f(*[1], 2, **{"c": 3})  # (1, 2, 3)
```

---

## 7. Forwarding: The Killer Use Case

The most important real-world pattern: **pass everything through** to another function.

### Forwarding with `*args, **kwargs`

```python
def logged(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"Returned {result}")
        return result
    return wrapper

@logged
def add(a, b):
    return a + b

add(2, 3)
# Calling add with (2, 3) {}
# Returned 5
```

The wrapper doesn't know or care what arguments `add` takes — `*args, **kwargs` forwards them transparently. This is exactly why decorators work on **any** function.

### Forwarding to `print`

```python
def my_print(*args, **kwargs):
    print("[LOG]", end=" ")
    print(*args, **kwargs)

my_print("hello", "world", sep=" | ")
# [LOG] hello | world
```

### Forwarding to a class constructor

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

def make_point(*args, **kwargs):
    return Point(*args, **kwargs)

p = make_point(3, 4)
p2 = make_point(x=3, y=4)
```

---

## 8. Common Patterns and Idioms

### Pattern 1: `None` sentinel for optional mutable defaults

```python
def append_item(item, lst=None, **options):
    if lst is None:
        lst = []
    lst.append(item)
    return lst, options
```

### Pattern 2: Wrapper that modifies kwargs

```python
def with_retries(func):
    def wrapper(*args, **kwargs):
        kwargs.setdefault("retries", 3)
        return func(*args, **kwargs)
    return wrapper
```

### Pattern 3: Filtering kwargs

```python
def safe_call(func, **kwargs):
    import inspect
    sig = inspect.signature(func)
    valid = {k: v for k, v in kwargs.items() if k in sig.parameters}
    return func(**valid)

def add(a, b):
    return a + b

safe_call(add, a=1, b=2, unused=99)   # 3
```

### Pattern 4: Building dicts dynamically

```python
def make_dict(**kwargs):
    return dict(kwargs)

make_dict(a=1, b=2)   # {'a': 1, 'b': 2}
```

### Pattern 5: `dict` constructor equivalence

```python
dict(a=1, b=2)            # {'a': 1, 'b': 2}
dict([("a", 1), ("b", 2)]) # {'a': 1, 'b': 2}
dict(**{"a": 1})          # {'a': 1}
```

### Pattern 6: Merging dicts (Python 3.9+)

```python
defaults = {"host": "localhost", "port": 8080}
overrides = {"port": 9090}

def connect(**config):
    merged = {**defaults, **config}
    print(merged)

connect(**overrides)
# {'host': 'localhost', 'port': 9090}
```

### Pattern 7: `*args` for variadic math

```python
def average(*nums):
    if not nums:
        return 0
    return sum(nums) / len(nums)

average(1, 2, 3, 4)   # 2.5
```

### Pattern 8: `functools.partial` + `**kwargs`

```python
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
square(5)   # 25
```

---

## 9. `*args` vs Passing a List

```python
def f(*args):
    print(args)

nums = [1, 2, 3]

f(nums)      # ([1, 2, 3],)  — one argument, a list
f(*nums)     # (1, 2, 3)     — three arguments unpacked
```

**Rule:** if you have a list and want its items as separate arguments, use `*`.

---

## 10. Introspection: Inspecting What You Got

### `args` and `kwargs` are ordinary objects

```python
def f(*args, **kwargs):
    print("count args:", len(args))
    print("count kwargs:", len(kwargs))
    print("kwargs keys:", list(kwargs.keys()))
    print("kwargs values:", list(kwargs.values()))
    for k, v in kwargs.items():
        print(f"  {k} = {v}")

f(1, 2, 3, a=10, b=20)
```

### Checking for a specific kwarg

```python
def configure(**kwargs):
    if "debug" in kwargs:
        print("debug mode:", kwargs["debug"])
    else:
        print("debug off")

configure(debug=True)
configure()
```

### Using `kwargs.get()` with defaults

```python
def request(url, **options):
    timeout = options.get("timeout", 30)
    method = options.get("method", "GET")
    print(f"{method} {url} timeout={timeout}")

request("https://example.com", method="POST")
```

---

## 11. Interaction with Positional-Only Parameters (`/`)

Python 3.8+ lets you mark parameters as **positional-only** with `/`:

```python
def f(a, b, /, c, d):
    return a, b, c, d

f(1, 2, 3, 4)       # OK
f(1, 2, c=3, d=4)   # OK
f(a=1, b=2, c=3, d=4)  # TypeError — a, b are positional-only
```

Combine `/` and `*` for full control:

```python
def full(pos_only, /, regular, *, kw_only):
    return pos_only, regular, kw_only

full(1, 2, kw_only=3)     # OK
full(1, regular=2, kw_only=3)  # OK
full(pos_only=1, regular=2, kw_only=3)  # TypeError
```

**The complete parameter ordering rule (modern Python):**

```
positional-only (/) → positional-or-keyword → *args → keyword-only → **kwargs
```

---

## 12. Gotchas and Pitfalls

### Gotcha 1: Forgetting that `*args` is a tuple

```python
def f(*args):
    args.append(1)   # AttributeError: 'tuple' object has no attribute 'append'
```

Convert if you need to mutate:

```python
def f(*args):
    items = list(args)
    items.append(1)
```

### Gotcha 2: Passing a list without `*`

```python
def add(a, b):
    return a + b

add([1, 2], [3, 4])   # [1, 2, 3, 4] — list concatenation, not what you meant
add(*[1, 2])          # TypeError — missing b
```

### Gotcha 3: `**kwargs` keys must be strings

```python
f(**{1: "a"})   # TypeError: keywords must be strings
```

### Gotcha 4: Duplicate keyword arguments

```python
def f(a, **kwargs):
    print(a, kwargs)

f(1, a=2)   # TypeError: got multiple values for argument 'a'
```

### Gotcha 5: Positional argument collides with a keyword-only name

```python
def f(a, *, b):
    print(a, b)

f(1, 2)      # TypeError: f() takes 1 positional argument but 2 were given
```

### Gotcha 6: Unpacking a generator exhausts it

```python
def gen():
    yield 1
    yield 2

g = gen()
f(*g)   # works once
f(*g)   # now empty — generator is exhausted
```

### Gotcha 7: Unpacking order matters for positional args

```python
def f(a, b, c):
    return a, b, c

f(*[1, 2], 3)     # (1, 2, 3)  OK
f(1, *[2, 3])     # (1, 2, 3)  OK
f(*[1, 2, 3], 4)  # TypeError: too many positional arguments
```

### Gotcha 8: Mutable default + `**kwargs` confusion

```python
def f(settings={}):        # BAD
    settings["x"] = 1
    return settings

# vs
def f(**settings):         # OK — fresh dict every call
    settings["x"] = 1
    return settings
```

---

## 13. Real-World Examples

### Example 1: A generic logger decorator

```python
import functools

def logged(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"→ {func.__name__}({args}, {kwargs})")
        result = func(*args, **kwargs)
        print(f"← {result}")
        return result
    return wrapper

@logged
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Alice")
greet("Bob", greeting="Hi")
```

### Example 2: A flexible `curry` helper

```python
from functools import partial

def curry(func, *args, **kwargs):
    return partial(func, *args, **kwargs)

def add(a, b, c):
    return a + b + c

add_5 = curry(add, 5)
print(add_5(10, 20))       # 35
add_5_10 = curry(add, 5, 10)
print(add_5_10(c=20))      # 35
```

### Example 3: A config merger

```python
def merge_configs(*configs, **overrides):
    result = {}
    for cfg in configs:
        result.update(cfg)
    result.update(overrides)
    return result

base = {"host": "localhost", "port": 8080}
prod = {"port": 443, "tls": True}
final = merge_configs(base, prod, debug=False)
print(final)
# {'host': 'localhost', 'port': 443, 'tls': True, 'debug': False}
```

### Example 4: A variadic `max_by`

```python
def max_by(key, *items):
    return max(items, key=key)

max_by(len, "apple", "kiwi", "banana")   # "banana"
```

### Example 5: Wrapping `print` with a prefix

```python
def prefixed_print(prefix, *args, **kwargs):
    print(prefix, end=" ")
    print(*args, **kwargs)

prefixed_print("[INFO]", "server started on", 8080, sep=" ")
# [INFO] server started on 8080
```

### Example 6: Dynamic dispatch by kwargs

```python
def make_shape(shape, **dims):
    if shape == "circle":
        return {"shape": "circle", "radius": dims["radius"]}
    elif shape == "rect":
        return {"shape": "rect", "w": dims["w"], "h": dims["h"]}
    raise ValueError(f"unknown shape: {shape}")

make_shape("circle", radius=5)
make_shape("rect", w=3, h=4)
```

---

## 14. `*args` / `**kwargs` in Methods and Classes

### Methods

```python
class Calculator:
    def add(self, *nums):
        return sum(nums)

    def configure(self, **options):
        self.options = options

calc = Calculator()
calc.add(1, 2, 3, 4)          # 10
calc.configure(precision=2)   # {'precision': 2}
```

### `__init__` forwarding

```python
class Wrapper:
    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs

w = Wrapper(1, 2, x=3)
# w.args = (1, 2), w.kwargs = {'x': 3}
```

### Subclassing with forwarding

```python
class Base:
    def __init__(self, a, b):
        self.a, self.b = a, b

class Child(Base):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.extra = True
```

This is the **standard idiom** for cooperative multiple inheritance.

---

## 15. Introspecting Signatures

`inspect` tells you what a function accepts — useful when you're forwarding:

```python
import inspect

def f(a, b=2, *args, c, **kwargs):
    pass

sig = inspect.signature(f)
for name, param in sig.parameters.items():
    print(f"{name:10} kind={param.kind}  default={param.default}")
# a          kind=POSITIONAL_OR_KEYWORD  default=<class 'inspect._empty'>
# b          kind=POSITIONAL_OR_KEYWORD  default=2
# args       kind=VAR_POSITIONAL  default=<class 'inspect._empty'>
# c          kind=KEYWORD_ONLY  default=<class 'inspect._empty'>
# kwargs     kind=VAR_KEYWORD  default=<class 'inspect._empty'>
```

Parameter kinds: `POSITIONAL_ONLY`, `POSITIONAL_OR_KEYWORD`, `VAR_POSITIONAL`, `KEYWORD_ONLY`, `VAR_KEYWORD`.

---

## 16. Cheat Sheet

| Syntax | Where | Meaning |
|--------|-------|---------|
| `def f(*args)` | Definition | Collect extra positionals → tuple |
| `def f(**kwargs)` | Definition | Collect extra keywords → dict |
| `def f(a, *, b)` | Definition | `b` is keyword-only |
| `def f(a, /, b)` | Definition | `a` is positional-only |
| `f(*iterable)` | Call | Unpack iterable → positional args |
| `f(**mapping)` | Call | Unpack mapping → keyword args |
| `f(*a, **k)` | Call | Unpack both |
| `f(1, *[2, 3], **{"x": 4})` | Call | Mix fixed + unpacked |

**Parameter order (memorize):**

```
positional-only (/) → positional-or-keyword → default → *args → keyword-only → **kwargs
```

**The two rules that prevent 90% of bugs:**

1. `*` and `**` **collect** in definitions, **unpack** in calls.
2. `**kwargs` keys must be strings; `*args` is always a tuple; `**kwargs` is always a dict.

---

## 17. Key Takeaways

- `*args` = tuple of extra positional arguments
- `**kwargs` = dict of extra keyword arguments
- The names are conventions — only `*` / `**` matter
- In **calls**, `*` and `**` **unpack**; in **definitions**, they **collect**
- `*args, **kwargs` is the universal forwarding idiom — the backbone of decorators, wrappers, and subclass `__init__`
- Bare `*` forces keyword-only params; `/` forces positional-only
- Ordering rule: `pos-only → pos-or-kw → defaults → *args → kw-only → **kwargs`
- `**kwargs` keys must be valid identifier strings
- `*args` is immutable (tuple); convert to `list` if you need mutation
- Use `None` sentinels, not mutable defaults, even alongside `**kwargs`
- `functools.wraps` preserves metadata when wrapping with `*args, **kwargs`

---
