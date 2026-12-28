# Python Lambda Functions: Complete Fundamentals

## 1. What Is a Lambda?

A **lambda** is an **anonymous, single-expression function** created inline.

```python
square = lambda x: x ** 2
square(4)   # 16
```

It is exactly equivalent to:

```python
def square(x):
    return x ** 2
```

**Syntax:**

```python
lambda parameters: expression
```

- `lambda` keyword starts it
- **Parameters** — same rules as `def` (defaults, `*args`, `**kwargs`, keyword-only)
- **Expression** — a single expression, **implicitly returned**
- **No statements** — no `return`, no assignments, no `if/for/while` blocks, no annotations

---

## 2. Lambda vs `def` — The Real Difference

| Feature | `lambda` | `def` |
|---------|----------|-------|
| Name | Anonymous (unless assigned) | Named |
| Body | Single **expression** | Any statements |
| `return` | Implicit | Explicit or implicit |
| Statements (`if`, `for`, `try`) | ❌ Not allowed | ✅ Allowed |
| Docstring | ❌ Not supported | ✅ Supported |
| Type annotations | ❌ Not supported | ✅ Supported |
| Multiple expressions | ❌ | ✅ |
| Debugging (`__name__`) | `"<lambda>"` | Real name |
| Tracebacks | Less informative | Clear |
| Assignment inside body | ❌ | ✅ |

```python
# def can do everything lambda can, and more
def square(x):
    return x ** 2

# lambda is a shorthand for tiny, throwaway operations
square = lambda x: x ** 2
```

**Rule of thumb:** use `lambda` only when the function is **small, used once, and passed directly** to another function. Otherwise use `def`.

---

## 3. The Implicit Return

A lambda **returns its expression automatically** — no `return` keyword.

```python
add = lambda a, b: a + b
add(2, 3)   # 5
```

You **cannot** write `return` inside a lambda:

```python
f = lambda x: return x   # SyntaxError
```

The expression can be **any expression**, including conditionals and function calls:

```python
max_of = lambda a, b: a if a > b else b
max_of(3, 7)   # 7

lengths = lambda words: [len(w) for w in words]
lengths(["hi", "hello"])   # [2, 5]
```

Note: list comprehensions are **expressions**, so they're allowed. But `for` statements are not.

---

## 4. Parameters — Full Power

Lambdas accept the **same parameter forms** as `def`:

### Positional and default

```python
greet = lambda name, greeting="Hello": f"{greeting}, {name}"
greet("Alice")           # "Hello, Alice"
greet("Bob", "Hi")       # "Hi, Bob"
```

### `*args` and `**kwargs`

```python
sum_all = lambda *nums: sum(nums)
sum_all(1, 2, 3)         # 6

show = lambda **kw: ", ".join(f"{k}={v}" for k, v in kw.items())
show(a=1, b=2)           # "a=1, b=2"

mixed = lambda a, *args, **kwargs: (a, args, kwargs)
mixed(1, 2, 3, x=4)      # (1, (2, 3), {'x': 4})
```

### Keyword-only

```python
connect = lambda host, *, port=8080: f"{host}:{port}"
connect("example.com", port=443)   # "example.com:443"
connect("example.com", 443)        # TypeError
```

### Positional-only (Python 3.8+)

```python
f = lambda a, b, /, c: (a, b, c)
f(1, 2, 3)      # (1, 2, 3)
f(a=1, b=2, c=3)  # TypeError
```

### No parameters

```python
const = lambda: 42
const()         # 42
```

### Mutable default trap (same as `def`)

```python
bad = lambda item, lst=[]: (lst.append(item), lst)[1]
bad(1)   # [1]
bad(2)   # [1, 2]  ← shared list!

good = lambda item, lst=None: (lst or []).append(item)
```

The trap exists identically — lambdas don't protect you.

---

## 5. Where Lambdas Shine

Lambdas are **designed to be passed as arguments** to higher-order functions. That's their primary purpose.

### `sorted` with `key`

```python
words = ["banana", "kiwi", "apple", "fig"]
sorted(words, key=lambda w: len(w))
# ['fig', 'kiwi', 'apple', 'banana']

people = [("Alice", 30), ("Bob", 25), ("Carol", 35)]
sorted(people, key=lambda p: p[1])
# [('Bob', 25), ('Alice', 30), ('Carol', 35)]
```

### `map`

```python
nums = [1, 2, 3, 4]
list(map(lambda x: x ** 2, nums))      # [1, 4, 9, 16]
list(map(lambda x, y: x + y, [1, 2], [10, 20]))  # [11, 22]
```

### `filter`

```python
nums = [1, 2, 3, 4, 5, 6]
list(filter(lambda x: x % 2 == 0, nums))   # [2, 4, 6]
list(filter(lambda x: x > 3, nums))        # [4, 5, 6]
```

### `reduce` (from `functools`)

```python
from functools import reduce

nums = [1, 2, 3, 4]
reduce(lambda a, b: a + b, nums)       # 10
reduce(lambda a, b: a * b, nums)       # 24
reduce(lambda a, b: a + b, nums, 100)  # 110 (with initial)
```

### `max` / `min` with `key`

```python
words = ["apple", "kiwi", "banana"]
max(words, key=lambda w: len(w))       # "banana"
min(words, key=lambda w: len(w))       # "kiwi"
```

### `any` / `all`

```python
nums = [1, 2, 3, 4]
any(lambda x: x > 3 for x in nums)     # True
all(lambda x: x > 0 for x in nums)     # True
```

(Note: `any`/`all` take an iterable; the generator expression uses the lambda-like logic.)

### `itertools` and friends

```python
from itertools import groupby

data = [("a", 1), ("a", 2), ("b", 3)]
for key, group in groupby(data, key=lambda x: x[0]):
    print(key, list(group))
# a [('a', 1), ('a', 2)]
# b [('b', 3)]
```

---

## 6. Assigning a Lambda to a Name — When It's Bad

You *can* assign a lambda to a variable, but **if you're naming it, use `def`**:

```python
# ❌ Bad — loses docstrings, tracebacks, annotations
square = lambda x: x ** 2

# ✅ Good
def square(x):
    """Return x squared."""
    return x ** 2
```

The only reasons to name a lambda:

1. **Quick throwaway in a REPL/notebook**
2. **Inside a dict of handlers** (where `def` can't be used inline)
3. **Default argument for a callback parameter**

```python
# Acceptable: dispatch table
handlers = {
    "add": lambda a, b: a + b,
    "sub": lambda a, b: a - b,
    "mul": lambda a, b: a * b,
}
handlers["add"](3, 4)   # 7
```

---

## 7. Lambda Inside Other Functions

### Returning a lambda (closures)

```python
def make_multiplier(n):
    return lambda x: x * n

double = make_multiplier(2)
triple = make_multiplier(3)
double(5), triple(5)   # (10, 15)
```

### Immediate invocation (IIFE)

```python
result = (lambda x, y: x + y)(3, 4)
result   # 7
```

### Lambda as default argument

```python
def apply(x, func=lambda v: v * 2):
    return func(x)

apply(5)              # 10
apply(5, lambda v: v + 1)   # 6
```

### Lambda in a comprehension

```python
functions = [lambda x, n=n: x + n for n in range(3)]
[f(10) for f in functions]   # [10, 11, 12]
```

The `n=n` default is **essential** here — see the late-binding gotcha below.

---

## 8. Conditionals in Lambda

Since `if/else` **statements** are forbidden, use the **ternary expression**:

```python
sign = lambda x: "negative" if x < 0 else "non-negative"
sign(-5)   # "negative"
sign(5)    # "non-negative"
```

Chained:

```python
grade = lambda s: "A" if s >= 90 else ("B" if s >= 80 else "C")
grade(85)   # "B"
```

`if` **without** `else` is not allowed (it's a statement, not an expression):

```python
f = lambda x: x if x > 0      # SyntaxError
```

---

## 9. Built-in Functions That Return Lambdas

### `operator` module alternatives

For simple operations, `operator` functions are **faster and clearer** than lambdas:

```python
import operator

sorted([(1, "b"), (2, "a")], key=operator.itemgetter(1))
# [(2, 'a'), (1, 'b')]

reduce(operator.add, [1, 2, 3, 4])   # 10
list(map(operator.mul, [1, 2, 3], [4, 5, 6]))  # [4, 10, 18]

# vs lambda equivalents
sorted([(1, "b"), (2, "a")], key=lambda t: t[1])
reduce(lambda a, b: a + b, [1, 2, 3, 4])
```

`operator.itemgetter`, `operator.attrgetter`, `operator.methodcaller` are often better than lambdas in hot paths.

### `functools.partial`

```python
from functools import partial

def power(base, exp):
    return base ** exp

square = partial(power, exp=2)
square(5)   # 25

# vs lambda
square = lambda base: power(base, 2)
```

`partial` is often cleaner for pre-filling arguments.

---

## 10. Late-Binding Gotcha (The Classic Trap)

Lambdas **capture variables by reference**, not by value. This bites in loops:

```python
# ❌ BROKEN — all lambdas see the final i
functions = [lambda: i for i in range(3)]
[f() for f in functions]   # [2, 2, 2]

# ✅ FIX 1 — default argument binds at definition time
functions = [lambda i=i: i for i in range(3)]
[f() for f in functions]   # [0, 1, 2]

# ✅ FIX 2 — factory function
def make(i):
    return lambda: i

functions = [make(i) for i in range(3)]
[f() for f in functions]   # [0, 1, 2]
```

This is the **#1 lambda bug** in real code. Always bind loop variables via default arguments or a factory.

---

## 11. Lambda Limitations — What You Can't Do

```python
# ❌ No statements
f = lambda x: if x > 0: return x          # SyntaxError
f = lambda x: print(x); return x          # SyntaxError

# ❌ No assignment
f = lambda x: y = x + 1                   # SyntaxError
# (Walrus := works in Python 3.8+ but is ugly — avoid)

# ❌ No annotations
f = lambda x: int: x                      # SyntaxError

# ❌ No docstring
f = lambda x: x
f.__doc__   # None

# ❌ No * unpacking in the body (only in params)
f = lambda: *[1, 2]                       # SyntaxError (except in 3.11+ return-unpacking)

# ❌ No yield (generators need def)
f = lambda: (yield 1)                     # SyntaxError

# ❌ No await (async needs def)
f = lambda: await coro()                  # SyntaxError
```

**If you hit any of these, use `def`.**

---

## 12. Lambda with Comprehensions — The Overlap

Comprehensions are often **clearer** than `map`/`filter` with lambdas:

```python
nums = [1, 2, 3, 4, 5]

# lambda + map
list(map(lambda x: x ** 2, nums))

# comprehension — usually preferred
[x ** 2 for x in nums]

# lambda + filter
list(filter(lambda x: x % 2 == 0, nums))

# comprehension — usually preferred
[x for x in nums if x % 2 == 0]
```

**When to prefer `map`/`filter` + lambda:** when you already have a **named function** to apply.

```python
def is_even(x):
    return x % 2 == 0

list(filter(is_even, nums))   # no lambda needed
```

---

## 13. Debugging Lambdas

Lambdas have poor introspection:

```python
f = lambda x: x + 1
f.__name__      # '<lambda>'
f.__doc__       # None
```

Tracebacks show `<lambda>` instead of a meaningful name:

```
Traceback (most recent call last):
  File "demo.py", line 3, in <module>
    f()
  File "demo.py", line 1, in <lambda>
    f = lambda x: x + 1
TypeError: <lambda>() missing 1 required positional argument: 'x'
```

For anything you'll debug, prefer `def`.

---

## 14. Performance

Lambdas are **not faster** than `def` — they compile to the same function objects. The only micro-difference is name lookup, which is negligible. Choose based on **readability**, not speed.

```python
import timeit

print(timeit.timeit("f(2)", "f = lambda x: x + 1", number=1_000_000))
print(timeit.timeit("f(2)", "def f(x): return x + 1", number=1_000_000))
# Nearly identical
```

For hot loops, `operator.itemgetter`/`attrgetter` can be measurably faster than lambdas because they're C-implemented.

---

## 15. Real-World Patterns

### Pattern 1: Sort by multiple keys

```python
people = [("Alice", 30), ("Bob", 25), ("Alice", 20)]
sorted(people, key=lambda p: (p[0], p[1]))
# [('Alice', 20), ('Alice', 30), ('Bob', 25)]
```

### Pattern 2: Sort dict items by value

```python
scores = {"alice": 90, "bob": 85, "carol": 95}
sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
# [('carol', 95), ('alice', 90), ('bob', 85)]
```

### Pattern 3: Dispatch table

```python
def calculate(op, a, b):
    ops = {
        "+": lambda: a + b,
        "-": lambda: a - b,
        "*": lambda: a * b,
        "/": lambda: a / b if b else float("inf"),
    }
    return ops[op]()

calculate("+", 3, 4)   # 7
```

### Pattern 4: Composing functions

```python
compose = lambda f, g: lambda x: f(g(x))

double = lambda x: x * 2
inc = lambda x: x + 1

h = compose(double, inc)
h(3)   # 8  (double(inc(3)))
```

### Pattern 5: Lazy defaults in class methods

```python
class Cache:
    def __init__(self, key=lambda x: x):
        self.key = key

c = Cache(key=lambda x: x.lower())
c.key("HELLO")   # "hello"
```

### Pattern 6: Transformation pipelines

```python
pipeline = [
    lambda x: x.strip(),
    lambda x: x.lower(),
    lambda x: x.replace(" ", "_"),
]

def clean(text):
    for step in pipeline:
        text = step(text)
    return text

clean("  Hello World  ")   # "hello_world"
```

### Pattern 7: Callback configuration

```python
def on_event(event, handler=lambda e: print(f"event: {e}")):
    handler(event)

on_event("click")
on_event("click", lambda e: print(f"CLICKED: {e.upper()}"))
```

---

## 16. Lambda vs Named Function — Decision Guide

```python
# Use lambda when:
# ✅ Passed directly to a built-in (sorted, map, filter, reduce, max)
# ✅ Single short expression
# ✅ Used exactly once
# ✅ In a dispatch dict / config table

# Use def when:
# ❌ You're assigning it to a name
# ❌ Body needs statements (if/for/try/assignment)
# ❌ You need a docstring, annotations, or clear tracebacks
# ❌ It's called from multiple places
# ❌ It's part of public API
```

**The golden rule:** if you find yourself naming a lambda, you almost certainly want `def`.

---

## 17. Cheat Sheet

| Concept | Syntax / Example |
|---------|------------------|
| Basic | `lambda x: x + 1` |
| Multiple params | `lambda a, b: a + b` |
| Default | `lambda x=0: x * 2` |
| `*args` | `lambda *a: sum(a)` |
| `**kwargs` | `lambda **k: list(k)` |
| Keyword-only | `lambda x, *, y=1: x + y` |
| Positional-only | `lambda a, /, b: a + b` |
| Ternary | `lambda x: "even" if x % 2 == 0 else "odd"` |
| Comprehension in body | `lambda xs: [x * 2 for x in xs]` |
| IIFE | `(lambda x: x + 1)(5)` |
| Closure | `lambda n: lambda x: x * n` |
| Late-binding fix | `lambda i=i: i` |

**Built-ins that accept lambdas:**
`sorted`, `map`, `filter`, `reduce`, `max`, `min`, `any`, `all`, `itertools.groupby`, `itertools.takewhile`, `functools.partial`, `list.sort`

---

## 18. Key Takeaways

- `lambda` = anonymous single-expression function; **implicit return**
- Syntax: `lambda params: expression`
- **Same parameter rules** as `def` (defaults, `*args`, `**kwargs`, keyword-only, positional-only)
- **No statements** — no `return`, no `if` blocks, no assignments, no `for`, no `try`, no annotations, no docstrings
- **Use in function calls**, not assigned to names
- Primary use: `key=` for `sorted`/`max`/`min`, and arguments to `map`/`filter`/`reduce`
- **Late-binding trap**: loop variables captured by reference — fix with `i=i` default
- **No speed advantage** over `def` — choose by readability
- `operator.itemgetter` / `attrgetter` often beat lambdas in hot paths
- If you're naming it, or it needs statements, use `def`

---

