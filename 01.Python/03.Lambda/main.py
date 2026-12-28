"""
=====================================================================
 COMPLETE LAMBDA FUNCTIONS DEMO
 Covers: basic syntax, parameter forms (*args, **kwargs, defaults,
 keyword-only, positional-only), implicit return, higher-order built-ins,
 closures, IIFE, ternary conditionals, operator module alternatives,
 functools.partial, late-binding gotcha + fixes, comprehensions vs
 map/filter, introspection/debugging, real-world patterns.
=====================================================================
"""

import functools
import operator
import timeit
from functools import partial, reduce
from itertools import groupby


# ---------------------------------------------------------------------
# 1. BASIC SYNTAX & IMPLICIT RETURN
# ---------------------------------------------------------------------
square = lambda x: x ** 2
add = lambda a, b: a + b
const = lambda: 42


# ---------------------------------------------------------------------
# 2. PARAMETER FORMS
# ---------------------------------------------------------------------
greet = lambda name, greeting="Hello": f"{greeting}, {name}"
sum_all = lambda *nums: sum(nums)
show_kwargs = lambda **kw: ", ".join(f"{k}={v}" for k, v in kw.items())
mixed = lambda a, *args, **kwargs: (a, args, kwargs)
connect = lambda host, *, port=8080: f"{host}:{port}"
pos_only = lambda a, b, /, c: (a, b, c)


# ---------------------------------------------------------------------
# 3. CONDITIONALS (TERNARY ONLY — NO if/else STATEMENTS)
# ---------------------------------------------------------------------
sign = lambda x: "negative" if x < 0 else "non-negative"
grade = lambda s: "A" if s >= 90 else ("B" if s >= 80 else "C")


# ---------------------------------------------------------------------
# 4. COMPREHENSION INSIDE LAMBDA (EXPRESSION, ALLOWED)
# ---------------------------------------------------------------------
lengths = lambda words: [len(w) for w in words]
evens_only = lambda nums: [n for n in nums if n % 2 == 0]


# ---------------------------------------------------------------------
# 5. CLOSURES & HIGHER-ORDER FUNCTIONS
# ---------------------------------------------------------------------
def make_multiplier(n):
    """Return a lambda closing over n."""
    return lambda x: x * n


def apply(x, func=lambda v: v * 2):
    """Lambda as default argument."""
    return func(x)


compose = lambda f, g: lambda x: f(g(x))
double = lambda x: x * 2
inc = lambda x: x + 1


# ---------------------------------------------------------------------
# 6. DISPATCH TABLE (LAMBDA IN A DICT)
# ---------------------------------------------------------------------
def calculate(op, a, b):
    """Dispatch via dict of lambdas."""
    ops = {
        "+": lambda: a + b,
        "-": lambda: a - b,
        "*": lambda: a * b,
        "/": lambda: a / b if b else float("inf"),
    }
    return ops[op]()


# ---------------------------------------------------------------------
# 7. LATE-BINDING GOTCHA + FIXES
# ---------------------------------------------------------------------
# ❌ Broken: all lambdas capture the final i
broken_functions = [lambda: i for i in range(3)]

# ✅ Fix 1: default argument binds at definition time
fixed_default = [lambda i=i: i for i in range(3)]

# ✅ Fix 2: factory function
def make_getter(i):
    return lambda: i

fixed_factory = [make_getter(i) for i in range(3)]


# ---------------------------------------------------------------------
# 8. REAL-WORLD PATTERNS
# ---------------------------------------------------------------------
def sort_people_multikey(people):
    """Sort tuples by (name, age)."""
    return sorted(people, key=lambda p: (p[0], p[1]))


def sort_scores_by_value(scores):
    """Sort dict items by value descending."""
    return sorted(scores.items(), key=lambda kv: kv[1], reverse=True)


def group_pairs_by_first(pairs):
    """itertools.groupby with a lambda key."""
    pairs = sorted(pairs, key=lambda p: p[0])   # groupby needs sorted input
    return [(key, list(group)) for key, group in groupby(pairs, key=lambda x: x[0])]


pipeline = [
    lambda x: x.strip(),
    lambda x: x.lower(),
    lambda x: x.replace(" ", "_"),
]

def clean(text):
    """Transformation pipeline."""
    for step in pipeline:
        text = step(text)
    return text


def on_event(event, handler=lambda e: print(f"    [event] {e}")):
    """Callback configuration via lambda default."""
    handler(event)


# ---------------------------------------------------------------------
# 9. OPERATOR MODULE ALTERNATIVES
# ---------------------------------------------------------------------
def operator_alternatives():
    """Show operator.* vs lambda equivalents."""
    pairs = [(1, "b"), (2, "a"), (3, "c")]
    by_second_op = sorted(pairs, key=operator.itemgetter(1))
    by_second_lam = sorted(pairs, key=lambda t: t[1])

    sum_op = reduce(operator.add, [1, 2, 3, 4])
    sum_lam = reduce(lambda a, b: a + b, [1, 2, 3, 4])

    mul_op = list(map(operator.mul, [1, 2, 3], [4, 5, 6]))
    mul_lam = list(map(lambda a, b: a * b, [1, 2, 3], [4, 5, 6]))

    return {
        "sorted_op": by_second_op,
        "sorted_lam": by_second_lam,
        "sum_op": sum_op,
        "sum_lam": sum_lam,
        "mul_op": mul_op,
        "mul_lam": mul_lam,
    }


# ---------------------------------------------------------------------
# 10. FUNCTOOLS.PARTIAL VS LAMBDA
# ---------------------------------------------------------------------
def power(base, exp):
    return base ** exp

square_partial = partial(power, exp=2)
square_lambda = lambda base: power(base, 2)


# =====================================================================
# DEMO / TEST RUNNER
# =====================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("1. BASIC SYNTAX & IMPLICIT RETURN")
    print("=" * 70)
    print("  square(4)        :", square(4))
    print("  add(2, 3)        :", add(2, 3))
    print("  const()          :", const())

    print("\n" + "=" * 70)
    print("2. PARAMETER FORMS")
    print("=" * 70)
    print("  greet('Alice')              :", greet("Alice"))
    print("  greet('Bob', 'Hi')          :", greet("Bob", "Hi"))
    print("  sum_all(1,2,3,4)            :", sum_all(1, 2, 3, 4))
    print("  sum_all()                   :", sum_all())
    print("  show_kwargs(a=1,b=2)        :", show_kwargs(a=1, b=2))
    print("  mixed(1,2,3,x=4)            :", mixed(1, 2, 3, x=4))
    print("  connect('example.com',port=443):", connect("example.com", port=443))
    print("  pos_only(1,2,3)             :", pos_only(1, 2, 3))
    try:
        pos_only(a=1, b=2, c=3)
    except TypeError as e:
        print("  pos_only(a=1,...)           : TypeError ->", e)

    print("\n" + "=" * 70)
    print("3. CONDITIONALS (TERNARY)")
    print("=" * 70)
    print("  sign(-5)   :", sign(-5), "| sign(5):", sign(5))
    print("  grade(95)  :", grade(95), "| grade(85):", grade(85), "| grade(75):", grade(75))

    print("\n" + "=" * 70)
    print("4. COMPREHENSION INSIDE LAMBDA")
    print("=" * 70)
    print("  lengths(['hi','hello'])     :", lengths(["hi", "hello"]))
    print("  evens_only([1..6])          :", evens_only([1, 2, 3, 4, 5, 6]))

    print("\n" + "=" * 70)
    print("5. CLOSURES & HIGHER-ORDER FUNCTIONS")
    print("=" * 70)
    d = make_multiplier(2)
    t = make_multiplier(3)
    print("  make_multiplier(2)(5)       :", d(5))
    print("  make_multiplier(3)(5)       :", t(5))
    print("  apply(5)                    :", apply(5))
    print("  apply(5, lambda v: v+1)     :", apply(5, lambda v: v + 1))
    h = compose(double, inc)
    print("  compose(double, inc)(3)     :", h(3))   # double(4) = 8

    print("\n" + "=" * 70)
    print("6. DISPATCH TABLE")
    print("=" * 70)
    print("  calculate('+', 3, 4)        :", calculate("+", 3, 4))
    print("  calculate('*', 3, 4)        :", calculate("*", 3, 4))
    print("  calculate('/', 3, 0)        :", calculate("/", 3, 0))

    print("\n" + "=" * 70)
    print("7. LATE-BINDING GOTCHA + FIXES")
    print("=" * 70)
    print("  broken  [f() for f in ...]  :", [f() for f in broken_functions])
    print("  fixed   default i=i         :", [f() for f in fixed_default])
    print("  fixed   factory function    :", [f() for f in fixed_factory])

    print("\n" + "=" * 70)
    print("8. HIGHER-ORDER BUILT-INS")
    print("=" * 70)
    nums = [1, 2, 3, 4, 5, 6]
    print("  sorted by len               :",
          sorted(["banana", "kiwi", "apple", "fig"], key=lambda w: len(w)))
    print("  map x**2                    :", list(map(lambda x: x ** 2, nums)))
    print("  map x+y (two lists)         :",
          list(map(lambda x, y: x + y, [1, 2], [10, 20])))
    print("  filter even                 :", list(filter(lambda x: x % 2 == 0, nums)))
    print("  reduce add                  :", reduce(lambda a, b: a + b, nums))
    print("  reduce mul with init 100    :", reduce(lambda a, b: a * b, nums, 100))
    print("  max by len                  :", max(["apple", "kiwi", "banana"], key=lambda w: len(w)))
    print("  min by len                  :", min(["apple", "kiwi", "banana"], key=lambda w: len(w)))
    print("  any x>3                     :", any(x > 3 for x in nums))
    print("  all x>0                     :", all(x > 0 for x in nums))

    print("\n" + "=" * 70)
    print("9. REAL-WORLD PATTERNS")
    print("=" * 70)
    print("  sort_people_multikey        :",
          sort_people_multikey([("Alice", 30), ("Bob", 25), ("Alice", 20)]))
    print("  sort_scores_by_value        :",
          sort_scores_by_value({"alice": 90, "bob": 85, "carol": 95}))
    print("  group_pairs_by_first        :",
          group_pairs_by_first([("a", 1), ("a", 2), ("b", 3)]))
    print("  clean('  Hello World  ')    :", repr(clean("  Hello World  ")))
    print("  on_event('click')           :")
    on_event("click")
    print("  on_event('click', custom)   :")
    on_event("click", lambda e: print(f"    CLICKED: {e.upper()}"))

    print("\n" + "=" * 70)
    print("10. OPERATOR MODULE ALTERNATIVES")
    print("=" * 70)
    for k, v in operator_alternatives().items():
        print(f"  {k:12}: {v}")

    print("\n" + "=" * 70)
    print("11. FUNCTOOLS.PARTIAL VS LAMBDA")
    print("=" * 70)
    print("  square_partial(5)           :", square_partial(5))
    print("  square_lambda(5)            :", square_lambda(5))

    print("\n" + "=" * 70)
    print("12. COMPREHENSIONS VS MAP/FILTER+LAMBDA")
    print("=" * 70)
    print("  map+lambda                  :", list(map(lambda x: x ** 2, nums)))
    print("  comprehension               :", [x ** 2 for x in nums])
    print("  filter+lambda               :", list(filter(lambda x: x % 2 == 0, nums)))
    print("  comprehension               :", [x for x in nums if x % 2 == 0])

    print("\n" + "=" * 70)
    print("13. INTROSPECTION / DEBUGGING")
    print("=" * 70)
    print("  square.__name__             :", square.__name__)
    print("  square.__doc__              :", square.__doc__)
    print("  type(square)                :", type(square))

    print("\n" + "=" * 70)
    print("14. PERFORMANCE (lambda vs def — nearly identical)")
    print("=" * 70)
    t_lambda = timeit.timeit("f(2)", "f = lambda x: x + 1", number=200_000)
    t_def = timeit.timeit("f(2)", "def f(x): return x + 1", number=200_000)
    print(f"  lambda : {t_lambda:.4f}s")
    print(f"  def    : {t_def:.4f}s")

    print("\n" + "=" * 70)
    print("ALL LAMBDA DEMOS COMPLETED SUCCESSFULLY")
    print("=" * 70)