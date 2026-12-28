"""
=====================================================================
 COMPLETE ITERABLES & ITERATORS DEMO
 Covers: iterable vs iterator, iterator protocol (__iter__/__next__),
 iter()/next() incl. two-arg form, exhaustion, custom iterable vs
 iterator classes, generators, itertools, lazy evaluation, send/
 throw/close, yield from, pipelines, gotchas, performance.
=====================================================================
"""

from itertools import (
    accumulate, chain, combinations, compress, count, cycle,
    dropwhile, groupby, islice, permutations, product, repeat,
    takewhile, zip_longest,
)


# ---------------------------------------------------------------------
# 1. ITERABLE VS ITERATOR — BASIC DEMONSTRATION
# ---------------------------------------------------------------------
def demo_iterable_vs_iterator():
    nums = [1, 2, 3]        # iterable
    it = iter(nums)         # iterator
    print("    nums is iterable :", hasattr(nums, "__iter__"))
    print("    nums is iterator :", hasattr(nums, "__next__"))
    print("    it   is iterable :", hasattr(it, "__iter__"))
    print("    it   is iterator :", hasattr(it, "__next__"))
    print("    next(it) x3      :", next(it), next(it), next(it))
    try:
        next(it)
    except StopIteration:
        print("    4th next(it)     : StopIteration")


# ---------------------------------------------------------------------
# 2. THE ITERATOR PROTOCOL — CUSTOM CLASSES
# ---------------------------------------------------------------------
class RangeIterable:
    """Reusable iterable — returns a fresh iterator each time."""

    def __init__(self, n):
        self.n = n

    def __iter__(self):
        return RangeIterator(self.n)


class RangeIterator:
    """Iterator for RangeIterable."""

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


class OneShotRange:
    """Single-use iterator — __iter__ returns self."""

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


class Bag:
    """Iterable without __contains__ — 'in' falls back to iteration."""

    def __iter__(self):
        yield 1
        yield 2
        yield 3


# ---------------------------------------------------------------------
# 3. GENERATORS (EASIEST CUSTOM ITERATOR)
# ---------------------------------------------------------------------
def count_up_to(n):
    i = 0
    while i < n:
        yield i
        i += 1


def loud_squares(n):
    """Shows laziness — nothing runs until next() is called."""
    for i in range(n):
        print(f"    computing {i}")
        yield i ** 2


def flatten(nested):
    """yield from — delegates to sub-iterables."""
    for sub in nested:
        yield from sub


def accumulator():
    """send/throw/close demo — coroutine-style generator."""
    total = 0
    while True:
        try:
            x = yield total
            if x is None:
                break
            total += x
        except ValueError as e:
            print(f"    [accumulator] caught {e}")
            yield f"error: {e}"


# ---------------------------------------------------------------------
# 4. PIPELINE / LAZY CHAIN
# ---------------------------------------------------------------------
def pipeline(items, *funcs):
    for f in funcs:
        items = f(items)
    return items


# ---------------------------------------------------------------------
# 5. GOTCHAS (DEMONSTRATED SAFELY)
# ---------------------------------------------------------------------
def gotcha_single_use():
    it = iter([1, 2, 3])
    first = list(it)
    second = list(it)
    return first, second


def gotcha_stopiteration_inside_generator():
    """Safe version — uses next(it, None) to avoid RuntimeError."""
    def gen():
        it = iter([])
        v = next(it, None)
        yield v

    return list(gen())


def gotcha_modify_while_iterating():
    nums = [1, 2, 3, 4]
    # BAD: mutating during iteration skips elements
    bad = []
    for n in nums:
        if n % 2 == 0:
            bad.append(n)
            nums.remove(n)   # mutation
    good = [n for n in [1, 2, 3, 4] if n % 2 != 0]
    return bad, good


def gotcha_sum_strings():
    try:
        return sum(["a", "b"])
    except TypeError as e:
        return f"TypeError -> {e}"


def gotcha_max_empty():
    try:
        return max([])
    except ValueError as e:
        return f"ValueError -> {e}"


def gotcha_bad_iter_return():
    class Bad:
        def __iter__(self):
            return [1, 2, 3]   # not an iterator!

    try:
        for _ in Bad():
            pass
    except TypeError as e:
        return f"TypeError -> {e}"


# =====================================================================
# DEMO / TEST RUNNER
# =====================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("1. ITERABLE VS ITERATOR")
    print("=" * 70)
    demo_iterable_vs_iterator()

    print("\n" + "=" * 70)
    print("2. BUILT-IN ITERABLES VS ITERATORS")
    print("=" * 70)
    iterables = [[1, 2, 3], (1, 2, 3), {1, 2, 3}, {"a": 1}, "hello", range(3)]
    print("  Iterables (have __iter__, no __next__):")
    for obj in iterables:
        print(f"    {type(obj).__name__:10} "
              f"__iter__={hasattr(obj, '__iter__')} "
              f"__next__={hasattr(obj, '__next__')}")

    iterators = [
        iter([1, 2]), iter("hi"), enumerate([10, 20]),
        zip([1, 2], ["a", "b"]), map(str, [1, 2]),
        filter(None, [0, 1, 2]), reversed([1, 2, 3]),
    ]
    print("  Iterators (have both):")
    for it in iterators:
        print(f"    {type(it).__name__:22} "
              f"__iter__={hasattr(it, '__iter__')} "
              f"__next__={hasattr(it, '__next__')}")

    print("\n" + "=" * 70)
    print("3. iter() AND next()")
    print("=" * 70)
    it = iter([10, 20, 30])
    print("  next(it)          :", next(it))
    print("  next(it)          :", next(it))
    print("  next(it)          :", next(it))
    print("  next(it, 'none')  :", next(it, "none"))   # safe default
    print("  iter('abc')       :", list(iter("abc")))
    print("  two-arg iter()    :")
    counter = iter([1, 2, 3, 4, 5])
    for x in iter(lambda: next(counter, None), 4):
        print("   ", x)

    print("\n" + "=" * 70)
    print("4. MANUAL FOR-LOOP (PROTOCOL IN ACTION)")
    print("=" * 70)
    it = iter("abc")
    while True:
        try:
            ch = next(it)
            print("  got:", ch)
        except StopIteration:
            print("  loop ended via StopIteration")
            break

    print("\n" + "=" * 70)
    print("5. EXHAUSTION — ITERABLE VS ITERATOR")
    print("=" * 70)
    nums = [1, 2, 3]
    print("  list reusable     :", list(nums), list(nums))
    it = iter(nums)
    print("  iterator one-shot :", list(it), list(it))

    print("\n" + "=" * 70)
    print("6. CUSTOM CLASSES")
    print("=" * 70)
    r = RangeIterable(3)
    print("  RangeIterable(3)  :", list(r), list(r), "  <- reusable")
    o = OneShotRange(3)
    print("  OneShotRange(3)   :", list(o), list(o), "  <- one-shot")
    print("  'in' on Bag()     :", 2 in Bag(), 4 in Bag())

    print("\n" + "=" * 70)
    print("7. GENERATORS")
    print("=" * 70)
    g = count_up_to(3)
    print("  type(gen)         :", type(g).__name__)
    print("  __iter__ / __next__:",
          hasattr(g, "__iter__"), hasattr(g, "__next__"))
    print("  list(count_up_to) :", list(count_up_to(5)))

    print("  Laziness demo:")
    lg = loud_squares(3)          # nothing printed yet
    print("    next(lg) ->", next(lg))
    print("    next(lg) ->", next(lg))
    print("    next(lg) ->", next(lg))

    print("  yield from flatten:",
          list(flatten([[1, 2], [3, 4], [5]])))

    print("\n" + "=" * 70)
    print("8. send / throw / close")
    print("=" * 70)
    acc = accumulator()
    print("  prime (next)      :", next(acc))
    print("  send(10)          :", acc.send(10))
    print("  send(5)           :", acc.send(5))
    print("  throw(ValueError) :", acc.throw(ValueError("boom")))
    acc.close()
    print("  closed generator  :", end=" ")
    try:
        next(acc)
    except StopIteration:
        print("StopIteration (closed)")

    print("\n" + "=" * 70)
    print("9. ITERTOOLS — INFINITE")
    print("=" * 70)
    print("  count(10) first 5      :", list(islice(count(10), 5)))
    print("  count(10,2) first 5    :", list(islice(count(10, 2), 5)))
    print("  cycle('abc') first 7   :", list(islice(cycle("abc"), 7)))
    print("  repeat('x') 3          :", list(repeat("x", 3)))

    print("\n" + "=" * 70)
    print("10. ITERTOOLS — TERMINATING")
    print("=" * 70)
    print("  accumulate [1,2,3,4]   :", list(accumulate([1, 2, 3, 4])))
    print("  chain([1,2],[3,4])     :", list(chain([1, 2], [3, 4])))
    print("  takewhile < 5          :", list(takewhile(lambda x: x < 5, [1, 2, 6, 1])))
    print("  dropwhile < 5          :", list(dropwhile(lambda x: x < 5, [1, 2, 6, 1])))
    print("  islice(range(100),5)   :", list(islice(range(100), 5)))
    print("  islice(100, 2, 6)      :", list(islice(range(100), 2, 6)))
    print("  islice(100, 0, 10, 2)  :", list(islice(range(100), 0, 10, 2)))
    print("  compress('abcd',1010)  :", list(compress("abcd", [1, 0, 1, 0])))

    print("\n" + "=" * 70)
    print("11. ITERTOOLS — COMBINATORIC")
    print("=" * 70)
    print("  combinations(2)        :", list(combinations([1, 2, 3], 2)))
    print("  permutations(2)        :", list(permutations([1, 2, 3], 2)))
    print("  product([1,2],['a','b']):", list(product([1, 2], ["a", "b"])))

    print("\n" + "=" * 70)
    print("12. ITERTOOLS — GROUPBY & ZIP_LONGEST")
    print("=" * 70)
    data = [("a", 1), ("a", 2), ("b", 3)]
    groups = [(k, list(g)) for k, g in groupby(data, key=lambda x: x[0])]
    print("  groupby                :", groups)
    print("  zip_longest            :",
          list(zip_longest([1, 2], ["a", "b", "c"], fillvalue=None)))

    print("\n" + "=" * 70)
    print("13. BUILT-IN ITERATORS")
    print("=" * 70)
    print("  enumerate(['a','b'])   :", list(enumerate(["a", "b"])))
    print("  enumerate(start=1)     :", list(enumerate(["a", "b"], start=1)))
    print("  zip([1,2,3],['x','y']) :", list(zip([1, 2, 3], ["x", "y"])))
    print("  reversed([1,2,3])      :", list(reversed([1, 2, 3])))
    print("  map / filter           :",
          list(map(lambda x: x * 2, [1, 2, 3])),
          list(filter(lambda x: x > 1, [1, 2, 3])))

    print("\n" + "=" * 70)
    print("14. LAZY EVALUATION & PIPELINE")
    print("=" * 70)
    result = pipeline(
        range(10),
        lambda it: (n for n in it if n % 2 == 0),
        lambda it: (n ** 2 for n in it),
    )
    print("  pipeline even squares  :", list(result))

    gen_expr = (n ** 2 for n in range(10) if n % 2 == 0)
    print("  generator expression   :", list(gen_expr))

    print("  islice avoids material :",
          list(islice(range(1_000_000), 5)))

    print("\n" + "=" * 70)
    print("15. STAR UNPACKING CONSUMES ITERATORS")
    print("=" * 70)
    it = iter([1, 2, 3, 4])
    first, *rest = it
    print(f"  first={first} rest={rest} remaining={list(it)}")

    print("\n" + "=" * 70)
    print("16. ITERABLES THAT WORK WITH BUILT-INS")
    print("=" * 70)
    print("  sum(iter([1,2,3]))     :", sum(iter([1, 2, 3])))
    print("  max(iter([1,2,3]))     :", max(iter([1, 2, 3])))
    print("  any(x>2 ...)           :", any(x > 2 for x in [1, 2, 3]))
    print("  all(x>0 ...)           :", all(x > 0 for x in [1, 2, 3]))
    print("  dict([('a',1),('b',2)]) :",
          dict(iter([("a", 1), ("b", 2)])))

    print("\n" + "=" * 70)
    print("17. GOTCHAS")
    print("=" * 70)
    print("  single-use iterator    :", gotcha_single_use())
    print("  StopIteration in gen   :", gotcha_stopiteration_inside_generator())
    print("  modify while iterating :", gotcha_modify_while_iterating())
    print("  sum strings            :", gotcha_sum_strings())
    print("  max empty              :", gotcha_max_empty())
    print("  bad __iter__ return    :", gotcha_bad_iter_return())

    print("\n" + "=" * 70)
    print("18. __contains__ FALLBACK")
    print("=" * 70)
    print("  2 in Bag()             :", 2 in Bag())
    print("  4 in Bag()             :", 4 in Bag())

    print("\n" + "=" * 70)
    print("ALL ITERABLE/ITERATOR DEMOS COMPLETED SUCCESSFULLY")
    print("=" * 70)