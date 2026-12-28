# Python Iterables and Iterators: Complete Fundamentals

## 1. The Core Distinction

Two words that get confused constantly. Learn them once, correctly:

- **Iterable** — an object you **can iterate over**. It implements `__iter__()` which returns an **iterator**.
- **Iterator** — an object that **produces values one at a time** and remembers its position. It implements `__iter__()` (returns itself) and `__next__()`.

```python
nums = [1, 2, 3]        # iterable
it = iter(nums)         # iterator
next(it)                # 1
next(it)                # 2
next(it)                # 3
next(it)                # StopIteration
```

**Every iterator is an iterable, but not every iterable is an iterator.**

| | Iterable | Iterator |
|---|----------|----------|
| Has `__iter__` | ✅ | ✅ (returns `self`) |
| Has `__next__` | ❌ | ✅ |
| Can be looped over multiple times | ✅ (usually) | ❌ (exhausts) |
| Example | `list`, `str`, `dict`, `tuple`, `set`, `range`, generator | `iter([1,2,3])`, generator object, `enumerate`, `zip`, `map`, `filter` |

---

## 2. The Iterator Protocol

Python's iteration is built on two dunder methods:

```python
class MyIterable:
    def __iter__(self):
        return MyIterator()

class MyIterator:
    def __init__(self):
        self.n = 0

    def __iter__(self):
        return self          # an iterator returns itself

    def __next__(self):
        if self.n < 3:
            self.n += 1
            return self.n
        raise StopIteration  # signals "no more values"
```

The `for` loop is literally:

```python
it = iter(obj)
while True:
    try:
        value = next(it)
    except StopIteration:
        break
    # do something with value
```

`iter(obj)` calls `obj.__iter__()`. `next(it)` calls `it.__next__()`. `StopIteration` ends the loop.

---

## 3. Built-in Iterables

These are **iterables** (you can loop over them):

```python
[1, 2, 3]            # list
(1, 2, 3)            # tuple
{1, 2, 3}            # set
{"a": 1, "b": 2}     # dict (iterates keys)
"hello"              # str
range(10)            # range
b"bytes"             # bytes
frozenset({1, 2})    # frozenset
```

```python
for ch in "hello":
    print(ch)        # h e l l o

for k in {"a": 1, "b": 2}:
    print(k)         # a b
```

---

## 4. Built-in Iterators

These are **iterators** (produced by functions, exhaust after one pass):

```python
iter([1, 2, 3])           # list_iterator
iter("hello")             # str_iterator
enumerate([10, 20])       # enumerate object
zip([1, 2], ["a", "b"])   # zip object
map(str, [1, 2])          # map object
filter(None, [0, 1, 2])   # filter object
reversed([1, 2, 3])       # list_reverseiterator
```

```python
it = iter([1, 2, 3])
list(it)   # [1, 2, 3]
list(it)   # []   ← already exhausted!
```

---

## 5. `iter()` and `next()`

### `iter()` — get an iterator

```python
it = iter([1, 2, 3])
type(it)   # <class 'list_iterator'>
```

### `iter(callable, sentinel)` — two-argument form

Calls `callable()` until it returns `sentinel`:

```python
with open("file.txt") as f:
    for line in iter(f.readline, ""):
        print(line, end="")
```

Or infinite counter:

```python
it = iter(lambda: counter, 5)
```

### `next()` — get the next value

```python
it = iter([1, 2])
next(it)          # 1
next(it)          # 2
next(it)          # StopIteration
```

### `next(iterator, default)` — with fallback

```python
it = iter([])
next(it, "empty")   # "empty"  (no exception)
```

This is the clean way to avoid `StopIteration`:

```python
first = next(iter(items), None)
```

---

## 6. How the `for` Loop Actually Works

```python
for x in obj:
    body
```

is equivalent to:

```python
it = iter(obj)
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    body
```

This is why:
- `for` works on **any object** with `__iter__` / `__next__`
- `StopIteration` silently ends the loop
- You can manually drive iteration with `next()` outside a `for`

```python
it = iter("abc")
while True:
    try:
        ch = next(it)
        print(ch)
    except StopIteration:
        break
```

---

## 7. Exhaustion — The One-Shot Rule

Iterators are **single-use**. Once exhausted, they stay exhausted.

```python
nums = [1, 2, 3]       # iterable — reusable
it = iter(nums)        # iterator — one-shot

list(it)   # [1, 2, 3]
list(it)   # []   ← exhausted

list(nums) # [1, 2, 3]
list(nums) # [1, 2, 3]   ← iterable is reusable
```

A `for` loop creates a **fresh iterator** each time, so iterables work repeatedly:

```python
nums = [1, 2, 3]
for _ in range(2):
    for n in nums:      # fresh iterator each inner loop
        pass
```

But iterators do **not**:

```python
it = iter(nums)
for _ in range(2):
    for n in it:        # same iterator — second loop sees nothing
        pass
```

**Practical rule:** if you need to iterate twice over an iterator, **materialize it into a list first**:

```python
data = list(iterator)
# now iterate data as many times as you want
```

---

## 8. Generators Are Iterators

A **generator** is the easiest way to build a custom iterator. Using `yield`:

```python
def count_up_to(n):
    i = 0
    while i < n:
        yield i
        i += 1

gen = count_up_to(3)
type(gen)          # <class 'generator'>
next(gen)          # 0
next(gen)          # 1
next(gen)          # 2
next(gen)          # StopIteration
```

Generators **are** iterators: they have `__iter__` and `__next__`. They are also **iterables** (calling `iter(gen)` returns the same generator).

**Generators are lazy** — no values are computed until `next()` asks for them.

```python
def loud_squares(n):
    for i in range(n):
        print(f"  computing {i}")
        yield i ** 2

g = loud_squares(3)     # nothing printed yet
next(g)                 # "computing 0" → 0
next(g)                 # "computing 1" → 1
```

---

## 9. Custom Iterable vs Custom Iterator

### Option A: Separate classes (the "textbook" approach)

```python
class CountDownIterable:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        return CountDownIterator(self.start)


class CountDownIterator:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1
```

### Option B: One class that's both (simpler, but one-shot)

```python
class CountDown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1
```

**Warning:** Option B makes the object single-use. Better to return a **fresh iterator** from `__iter__` so the object can be looped repeatedly.

### Option C: Generator function (recommended)

```python
def count_down(start):
    while start > 0:
        yield start
        start -= 1

for n in count_down(3):
    print(n)   # 3 2 1
```

**90% of the time, a generator function is the right answer.** Use classes only when you need state, configuration, or the iterable/iterator split.

---

## 10. `itertools` — The Iterator Toolkit

Python's `itertools` module is the standard library of iterators.

### Infinite iterators

```python
from itertools import count, cycle, repeat

count(10)              # 10, 11, 12, ...
count(10, 2)           # 10, 12, 14, ...
cycle("abc")           # a, b, c, a, b, c, ...
repeat("x")            # x, x, x, ...
repeat("x", 3)         # x, x, x
```

### Terminating iterators

```python
from itertools import accumulate, chain, takewhile, dropwhile, islice, compress

accumulate([1, 2, 3, 4])                     # 1, 3, 6, 10
chain([1, 2], [3, 4])                        # 1, 2, 3, 4
takewhile(lambda x: x < 5, [1, 2, 6, 1])     # 1, 2
dropwhile(lambda x: x < 5, [1, 2, 6, 1])     # 6, 1
islice(range(100), 5)                         # 0, 1, 2, 3, 4
islice(range(100), 2, 6)                      # 2, 3, 4, 5
islice(range(100), 0, 10, 2)                  # 0, 2, 4, 6, 8
compress("abcd", [1, 0, 1, 0])                # a, c
```

### Combinatoric iterators

```python
from itertools import combinations, permutations, product

list(combinations([1, 2, 3], 2))   # [(1,2), (1,3), (2,3)]
list(permutations([1, 2, 3], 2))   # [(1,2),(1,3),(2,1),...]
list(product([1, 2], ["a", "b"]))  # [(1,'a'),(1,'b'),(2,'a'),(2,'b')]
```

### Grouping

```python
from itertools import groupby

data = [("a", 1), ("a", 2), ("b", 3)]
for key, group in groupby(data, key=lambda x: x[0]):
    print(key, list(group))
# a [('a', 1), ('a', 2)]
# b [('b', 3)]
```

**Note:** `groupby` requires **sorted** input for correct grouping.

---

## 11. Common Built-in Iterators

### `enumerate`

```python
for i, v in enumerate(["a", "b", "c"]):
    print(i, v)        # 0 a, 1 b, 2 c

enumerate(["a", "b"], start=1)   # (1, 'a'), (2, 'b')
```

### `zip`

```python
for a, b in zip([1, 2, 3], ["x", "y", "z"]):
    print(a, b)

zip([1, 2, 3], ["x", "y"])       # stops at shortest: [(1,'x'), (2,'y')]
```

### `zip_longest` (from `itertools`)

```python
from itertools import zip_longest
list(zip_longest([1, 2], ["a", "b", "c"], fillvalue=None))
# [(1, 'a'), (2, 'b'), (None, 'c')]
```

### `reversed`

```python
reversed([1, 2, 3])    # iterator: 3, 2, 1
```

### `sorted` returns a list (not iterator), `list.sort` sorts in place

---

## 12. Lazy Evaluation and Why It Matters

Iterators compute **on demand**. This enables:

### Infinite streams

```python
from itertools import count

for n in count():
    if n > 5:
        break
    print(n)   # 0 1 2 3 4 5
```

### Memory efficiency

```python
# Huge range — O(1) memory
sum(range(1_000_000_000))

# vs materialized list — O(n) memory
sum(list(range(1_000_000_000)))   # MemoryError on most machines
```

### Pipelining

```python
nums = range(1_000_000)
result = (
    n for n in nums
    if n % 2 == 0
)
even_squares = (n ** 2 for n in result)
print(next(even_squares))   # 4
```

Each stage is lazy. Only one element flows through the pipeline at a time.

---

## 13. Generators in Depth

### Generator expressions vs list comprehensions

```python
[x ** 2 for x in range(1_000_000)]   # builds full list in memory
(x ** 2 for x in range(1_000_000))   # lazy generator, O(1) memory
```

### `yield from` — delegate to another iterable

```python
def flatten(nested):
    for sub in nested:
        yield from sub     # yields each element of sub

list(flatten([[1, 2], [3, 4], [5]]))   # [1, 2, 3, 4, 5]
```

### Generator methods

```python
def gen():
    yield 1
    yield 2
    yield 3

g = gen()
next(g)        # 1
g.send(None)   # 2 (send with None works like next)
g.close()      # closes the generator
# next(g)      # StopIteration
```

`send()` can inject values **back into** the generator at the `yield` point — the basis of coroutines.

### `.throw()` and `.close()`

```python
g = gen()
g.throw(ValueError("boom"))   # raises inside the generator
g.close()                     # runs finally blocks, stops iteration
```

---

## 14. `send()`, `throw()`, `close()` — Coroutine Basics

```python
def accumulator():
    total = 0
    while True:
        x = yield total
        if x is None:
            break
        total += x

acc = accumulator()
next(acc)          # 0  (prime the generator)
acc.send(10)       # 10
acc.send(5)        # 15
acc.close()
```

This is how **generator-based coroutines** (pre-`async/await`) worked. Still useful for state machines.

---

## 15. `iter()` with `StopIteration` — The Gotcha

If you call `next()` manually and catch `StopIteration`, be careful inside **generators**:

```python
def gen():
    it = iter([1, 2])
    try:
        while True:
            yield next(it)
    except StopIteration:
        return          # ✅ correct
```

In Python 3.7+, a `StopIteration` escaping a generator becomes `RuntimeError`:

```python
def bad_gen():
    it = iter([])
    for x in it:
        pass
    next(it)            # ❌ raises StopIteration inside generator → RuntimeError
```

Rule: **don't call `next()` inside a generator without a `try/except`**, or use `next(it, None)`.

---

## 16. Reversed, Sorted, and Iterator Type Specifics

### `reversed()` works on sequences and objects with `__reversed__`

```python
reversed([1, 2, 3])    # ✅
reversed("abc")        # ✅
reversed({1: 2})       # ❌ TypeError (dict has no __reversed__)
```

### `sorted()` works on any iterable — returns a list

```python
sorted(iter([3, 1, 2]))    # [1, 2, 3]
sorted({"b", "a"})          # ['a', 'b']
```

### `list.sort()` is in-place; `sorted()` is functional

---

## 17. Consuming Iterators — Built-ins That Work

These built-ins **consume** any iterable (including iterators):

```python
sum(iter([1, 2, 3]))          # 6
max(iter([1, 2, 3]))          # 3
min(iter([1, 2, 3]))          # 1
any(x > 2 for x in [1, 2, 3]) # True
all(x > 0 for x in [1, 2, 3]) # True
list(iter([1, 2]))            # [1, 2]
tuple(iter([1, 2]))           # (1, 2)
set(iter([1, 2]))             # {1, 2}
dict([("a", 1), ("b", 2)])    # {'a': 1, 'b': 2}
len(list(iter(...)))          # len doesn't work on iterators directly
```

**`len()` does not work on iterators** — they don't know their length (and they'd be consumed). Use `len()` on iterables (lists, dicts, strings, ranges).

---

## 18. The `__contains__` Fallback

`x in obj` works on iterables **even without `__contains__`** — Python falls back to iterating:

```python
class Bag:
    def __iter__(self):
        yield 1
        yield 2
        yield 3

2 in Bag()     # True (iterates until found)
```

This is why `in` works on generators, but it's **O(n)** and consumes the iterator.

---

## 19. Unpacking Uses Iteration

```python
a, b, c = iter([1, 2, 3])
# a=1, b=2, c=3

first, *rest = iter([1, 2, 3, 4])
# first=1, rest=[2, 3, 4]

*rest, last = iter([1, 2, 3, 4])
# rest=[1, 2, 3], last=4
```

Star unpacking consumes the iterator:

```python
it = iter([1, 2, 3])
a, b, c = it
list(it)   # [] — exhausted by unpacking
```

---

## 20. Iterator Chains and Pipelines

Python doesn't have a full lazy pipeline library, but you can build one:

```python
def pipeline(items, *funcs):
    for f in funcs:
        items = f(items)
    return items

nums = range(10)
result = pipeline(
    nums,
    lambda it: (n for n in it if n % 2 == 0),
    lambda it: (n ** 2 for n in it),
)
list(result)   # [0, 4, 16, 36, 64]
```

Or with generator expressions directly:

```python
result = (n ** 2 for n in range(10) if n % 2 == 0)
list(result)   # [0, 4, 16, 36, 64]
```

Every stage is lazy. Values flow one at a time.

---

## 21. Performance Tips

### Generators vs lists

```python
# Memory: generator wins
sum(x ** 2 for x in range(10_000_000))         # ~0 extra memory
sum([x ** 2 for x in range(10_000_000)])       # ~400MB list

# Speed: list comprehension often slightly faster for small data
# (because the list is fully materialized in C)
```

### `itertools.islice` avoids materializing

```python
from itertools import islice
first_10 = list(islice(range(1_000_000), 10))   # O(1) extra
```

### `itertools.chain` avoids list concatenation

```python
from itertools import chain
for x in chain(list_a, list_b):
    ...   # no intermediate list
```

---

## 22. Gotchas

### Gotcha 1: Iterator is single-use

```python
it = iter([1, 2, 3])
print(list(it))   # [1, 2, 3]
print(list(it))   # []   ← surprise!
```

### Gotcha 2: `zip` stops at shortest

```python
list(zip([1, 2, 3], ["a", "b"]))   # [(1, 'a'), (2, 'b')]   ← 3 dropped
```

Use `zip_longest` from `itertools` if you need all.

### Gotcha 3: `enumerate` returns an iterator, not a list

```python
e = enumerate(["a", "b"])
list(e)     # [(0, 'a'), (1, 'b')]
list(e)     # []   ← exhausted
```

### Gotcha 4: `reversed()` on a dict

```python
reversed({"a": 1})   # TypeError
```

Dicts are iterable but not reversible (insertion order isn't "reverse-able" via `reversed`).

### Gotcha 5: Modifying while iterating

```python
nums = [1, 2, 3, 4]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)   # ❌ skips elements, mutates underlying data
```

Iterate over a copy, or build a new list:

```python
nums = [n for n in nums if n % 2 != 0]   # ✅
```

### Gotcha 6: `StopIteration` inside generators

```python
def gen():
    it = iter([])
    next(it)             # ❌ RuntimeError: generator raised StopIteration
    yield 1
```

Wrap with `try/except` or use `next(it, default)`.

### Gotcha 7: `sum()` on strings fails

```python
sum(["a", "b"])   # TypeError — sum starts at 0, 0 + "a" fails
```

Use `"".join(["a", "b"])`.

### Gotcha 8: `max()`/`min()` on empty iterables

```python
max([])                    # ValueError: max() arg is an empty sequence
max([], default=0)         # 0  ← use default=
```

---

## 23. `__iter__` Return Contract

`__iter__` **must return an iterator** — i.e., an object with `__next__`. Returning a non-iterator is an error:

```python
class Bad:
    def __iter__(self):
        return [1, 2, 3]   # ❌ list is iterable but not an iterator

for x in Bad():   # TypeError: iter() returned non-iterator
    pass
```

Return `iter([1, 2, 3])` instead.

---

## 24. The Full Iterator Protocol — Minimal Custom Class

```python
class Range:
    """Custom iterable producing 0..n-1, reusable."""

    def __init__(self, n):
        self.n = n

    def __iter__(self):
        return RangeIterator(self.n)


class RangeIterator:
    def __init__(self, n):
        self.i = 0
        self.n = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        value = self.i
        self.i += 1
        return value
```

```python
r = Range(3)
list(r)   # [0, 1, 2]
list(r)   # [0, 1, 2]   ← reusable because __iter__ returns a fresh iterator
```

Compare with a single-class version that **is** its own iterator:

```python
class OneShotRange:
    def __init__(self, n):
        self.i = 0
        self.n = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        self.i += 1
        return self.i - 1
```

```python
o = OneShotRange(3)
list(o)   # [0, 1, 2]
list(o)   # []   ← exhausted — this is the trade-off
```

---

## 25. Cheat Sheet

| Concept | Summary |
|---------|---------|
| Iterable | Has `__iter__()`, returns iterator |
| Iterator | Has `__iter__()` (returns `self`) and `__next__()` |
| `iter(obj)` | Calls `__iter__()` |
| `next(it)` | Calls `__next__()`, raises `StopIteration` at end |
| `for` loop | `iter()` → repeated `next()` → catches `StopIteration` |
| Exhaustion | Iterators are single-use; iterables are (usually) reusable |
| Generator | Easiest custom iterator — uses `yield` |
| `itertools` | `count`, `cycle`, `repeat`, `chain`, `islice`, `groupby`, `product`, `accumulate`, … |
| Built-in iterators | `enumerate`, `zip`, `map`, `filter`, `reversed` |
| Lazy evaluation | Values computed on demand — O(1) memory possible |
| `next(it, default)` | Safe next with fallback |
| `iter(callable, sentinel)` | Call until sentinel returned |
| `yield from` | Delegate to another iterable |
| `send()` | Inject value at `yield` point |

---

## 26. Key Takeaways

- **Iterable** = has `__iter__`; **Iterator** = has `__next__` (and `__iter__` returns `self`)
- Every iterator is an iterable, but not every iterable is an iterator
- `iter(obj)` → iterator; `next(it)` → next value; `StopIteration` → end
- The `for` loop is sugar over `iter()` + repeated `next()` + `StopIteration`
- Iterators are **one-shot**; iterables (lists, dicts, strings) can be re-iterated
- **Generators** (`yield`) are the easiest custom iterator — prefer them over classes
- `itertools` gives you infinite, terminating, combinatory, and grouping iterators
- Lazy evaluation enables infinite streams and memory-efficient pipelines
- `__iter__` must return an **iterator**, not just an iterable
- `next(it, default)` avoids `StopIteration` exceptions
- `StopIteration` escaping a generator becomes `RuntimeError` (Python 3.7+)
- `len()` doesn't work on iterators; `in` falls back to iterating on iterables without `__contains__`
- Star unpacking consumes iterators

---
