"""
=====================================================================
 COMPLETE *args / **kwargs DEMO
 Covers: collection, unpacking, ordering, forwarding, decorators,
 functools.partial, positional-only (/), keyword-only (*), inspect,
 classes/methods, super() forwarding, gotchas, real-world patterns.
=====================================================================
"""

import functools
import inspect
from functools import partial, wraps


# ---------------------------------------------------------------------
# 1. BASIC COLLECTION
# ---------------------------------------------------------------------
def demo_collect(*args, **kwargs):
    """*args -> tuple, **kwargs -> dict."""
    print("    args   :", args, f"({type(args).__name__})")
    print("    kwargs :", kwargs, f"({type(kwargs).__name__})")


def sum_all(*numbers):
    """Variadic sum."""
    return sum(numbers)


def show_info(**info):
    """Variadic keyword display."""
    return ", ".join(f"{k}={v}" for k, v in info.items())


# ---------------------------------------------------------------------
# 2. FIXED PARAMS BEFORE *args / **kwargs
# ---------------------------------------------------------------------
def greet(greeting, *names):
    """First positional binds to greeting; rest go to names."""
    return [f"{greeting}, {n}!" for n in names]


def create_user(username, **profile):
    """First positional binds to username; rest go to profile."""
    return f"Creating {username} with {profile}"


# ---------------------------------------------------------------------
# 3. PARAMETER ORDERING: pos-only -> pos-or-kw -> default -> *args
#                           -> keyword-only -> **kwargs
# ---------------------------------------------------------------------
def full_signature(pos1, pos2, default=0, *args, kw_only=1, **kwargs):
    """Shows the canonical parameter ordering rule."""
    return {
        "pos1": pos1, "pos2": pos2, "default": default,
        "args": args, "kw_only": kw_only, "kwargs": kwargs,
    }


def connect(host, *, port=8080, timeout=5):
    """Bare '*' makes everything after it keyword-only."""
    return f"Connecting to {host}:{port} (timeout={timeout}s)"


def pos_only_demo(a, b, /, c, d):
    """'/' makes a, b positional-only (Python 3.8+)."""
    return a, b, c, d


# ---------------------------------------------------------------------
# 4. UNPACKING AT THE CALL SITE
# ---------------------------------------------------------------------
def add3(a, b, c):
    """Fixed arity — used to demonstrate call-site unpacking."""
    return a + b + c


def describe(name, age):
    """Fixed kwargs — used to demonstrate ** unpacking."""
    return f"{name} is {age}"


def unpack_mix(a, b, c, d):
    """Used to demonstrate mixing fixed + unpacked args."""
    return a + b + c + d


# ---------------------------------------------------------------------
# 5. FORWARDING WITH *args, **kwargs (the killer use case)
# ---------------------------------------------------------------------
def logged(func):
    """Decorator that forwards *args/**kwargs transparently."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"    [logged] calling {func.__name__} args={args} kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"    [logged] returned {result!r}")
        return result
    return wrapper


@logged
def add(a, b):
    return a + b


@logged
def greet_person(name, greeting="Hello"):
    return f"{greeting}, {name}!"


def my_print(*args, **kwargs):
    """Forward to built-in print with a prefix."""
    print("    [LOG]", end=" ")
    print(*args, **kwargs)


class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


def make_point(*args, **kwargs):
    """Forward everything to a class constructor."""
    return Point(*args, **kwargs)


# ---------------------------------------------------------------------
# 6. COMMON PATTERNS
# ---------------------------------------------------------------------
def append_item(item, lst=None, **options):
    """None sentinel + kwargs alongside *args-style flexibility."""
    if lst is None:
        lst = []
    lst.append(item)
    return lst, options


def safe_call(func, **kwargs):
    """Filter kwargs to only those the function accepts."""
    sig = inspect.signature(func)
    valid = {k: v for k, v in kwargs.items() if k in sig.parameters}
    return func(**valid)


def merge_configs(*configs, **overrides):
    """Merge dicts + kwargs overrides."""
    result = {}
    for cfg in configs:
        result.update(cfg)
    result.update(overrides)
    return result


def make_dict(**kwargs):
    """Trivial kwargs-to-dict."""
    return dict(kwargs)


def average(*nums):
    """Variadic math with empty-args guard."""
    return sum(nums) / len(nums) if nums else 0


def max_by(key, *items):
    """Variadic max with key function."""
    return max(items, key=key)


def configure(**kwargs):
    """kwargs.get() with defaults."""
    return {
        "debug": kwargs.get("debug", False),
        "timeout": kwargs.get("timeout", 30),
    }


def prefixed_print(prefix, *args, **kwargs):
    """Forward to print with a prefix."""
    print(f"    {prefix}", end=" ")
    print(*args, **kwargs)


def curry(func, *args, **kwargs):
    """functools.partial wrapper."""
    return partial(func, *args, **kwargs)


def power(base, exponent):
    return base ** exponent


# ---------------------------------------------------------------------
# 7. DYNAMIC DISPATCH BY KWARGS
# ---------------------------------------------------------------------
def make_shape(shape, **dims):
    if shape == "circle":
        return {"shape": "circle", "radius": dims["radius"]}
    elif shape == "rect":
        return {"shape": "rect", "w": dims["w"], "h": dims["h"]}
    raise ValueError(f"unknown shape: {shape}")


# ---------------------------------------------------------------------
# 8. CLASSES & METHODS
# ---------------------------------------------------------------------
class Calculator:
    def add(self, *nums):
        return sum(nums)

    def configure(self, **options):
        self.options = options
        return options


class Wrapper:
    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs

    def __repr__(self):
        return f"Wrapper(args={self.args}, kwargs={self.kwargs})"


class Base:
    def __init__(self, a, b):
        self.a, self.b = a, b

    def __repr__(self):
        return f"Base({self.a}, {self.b})"


class Child(Base):
    """Cooperative multiple-inheritance idiom: forward to super()."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.extra = True

    def __repr__(self):
        return f"Child({self.a}, {self.b}, extra={self.extra})"


# ---------------------------------------------------------------------
# 9. GOTCHAS (demonstrated safely)
# ---------------------------------------------------------------------
def mutable_tuple_gotcha(*args):
    """*args is a tuple — can't append. Show the fix."""
    items = list(args)
    items.append("added")
    return tuple(items)


def dup_kwarg_demo(a, **kwargs):
    return a, kwargs


def filter_kwargs_demo(**kwargs):
    return kwargs


def safe_unpack_gen():
    """Generators exhaust after one unpack — show the fix."""
    gen = (i for i in (1, 2))
    first = add3(*gen, 3)  # consumes gen fully? no, add3 takes 3 args
    return first


# =====================================================================
# DEMO / TEST RUNNER
# =====================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("1. BASIC COLLECTION")
    print("=" * 70)
    print("  demo_collect(1, 2, 3, name='Alice', age=30):")
    demo_collect(1, 2, 3, name="Alice", age=30)
    print("  sum_all(1,2,3,4,5)     :", sum_all(1, 2, 3, 4, 5))
    print("  sum_all()              :", sum_all())
    print("  show_info(a=1, b=2)    :", show_info(a=1, b=2))

    print("\n" + "=" * 70)
    print("2. FIXED PARAMS BEFORE *args / **kwargs")
    print("=" * 70)
    print("  greet('Hello','A','B') :", greet("Hello", "A", "B"))
    print("  create_user(...)       :", create_user("alice", age=30, role="admin"))

    print("\n" + "=" * 70)
    print("3. PARAMETER ORDERING RULES")
    print("=" * 70)
    print("  full_signature(1,2,3,4,5, kw_only=99, extra='x'):")
    print("   ", full_signature(1, 2, 3, 4, 5, kw_only=99, extra="x"))
    print("  connect('example.com', port=443):",
          connect("example.com", port=443))
    print("  pos_only_demo(1, 2, 3, d=4)    :",
          pos_only_demo(1, 2, 3, d=4))
    try:
        pos_only_demo(a=1, b=2, c=3, d=4)
    except TypeError as e:
        print("  pos_only_demo(a=1,...)  : TypeError ->", e)

    print("\n" + "=" * 70)
    print("4. UNPACKING AT THE CALL SITE")
    print("=" * 70)
    print("  add3(*[1,2,3])         :", add3(*[1, 2, 3]))
    print("  add3(1, *[2,3])        :", add3(1, *[2, 3]))
    print("  describe(**{'name':'A','age':3}):",
          describe(**{"name": "A", "age": 3}))
    print("  unpack_mix(*[1,2], **{'c':3,'d':4}):",
          unpack_mix(*[1, 2], **{"c": 3, "d": 4}))
    print("  multiple unpackings    :")
    demo_collect(*[1, 2], *[3, 4], **{"a": 1}, **{"b": 2})

    print("\n" + "=" * 70)
    print("5. FORWARDING WITH *args, **kwargs")
    print("=" * 70)
    print("  add(2, 3):")
    print("   ->", add(2, 3))
    print("  greet_person('Bob', greeting='Hi'):")
    print("   ->", greet_person("Bob", greeting="Hi"))
    print("  my_print('hello','world', sep=' | '):")
    my_print("hello", "world", sep=" | ")
    print("  make_point(3, 4)        :", make_point(3, 4))
    print("  make_point(x=3, y=4)    :", make_point(x=3, y=4))

    print("\n" + "=" * 70)
    print("6. COMMON PATTERNS")
    print("=" * 70)
    print("  append_item(1)          :", append_item(1))
    print("  append_item(2)          :", append_item(2))
    print("  safe_call(add, a=1,b=2,unused=99):",
          safe_call(add, a=1, b=2, unused=99))
    print("  merge_configs(base, prod, debug=False):",
          merge_configs({"host": "localhost", "port": 8080},
                        {"port": 443, "tls": True},
                        debug=False))
    print("  make_dict(a=1,b=2)      :", make_dict(a=1, b=2))
    print("  average(1,2,3,4)        :", average(1, 2, 3, 4))
    print("  average()               :", average())
    print("  max_by(len,'a','kiwi','banana'):",
          max_by(len, "a", "kiwi", "banana"))
    print("  configure(debug=True)   :", configure(debug=True))
    print("  configure()             :", configure())
    print("  prefixed_print('[INFO]', 'started on', 8080, sep=' '):")
    prefixed_print("[INFO]", "started on", 8080, sep=" ")

    square = curry(power, exponent=2)
    print("  curry(power, exponent=2)(5) :", square(5))
    add5_10 = curry(add, 5, 10)
    print("  curry(add, 5, 10)(c=20)? -> actual add(5,10) =", add5_10())

    print("\n" + "=" * 70)
    print("7. DYNAMIC DISPATCH BY KWARGS")
    print("=" * 70)
    print("  make_shape('circle', radius=5) :",
          make_shape("circle", radius=5))
    print("  make_shape('rect', w=3, h=4)   :",
          make_shape("rect", w=3, h=4))

    print("\n" + "=" * 70)
    print("8. CLASSES & METHODS")
    print("=" * 70)
    calc = Calculator()
    print("  calc.add(1,2,3,4)       :", calc.add(1, 2, 3, 4))
    print("  calc.configure(precision=2):", calc.configure(precision=2))
    print("  Wrapper(1,2,x=3)        :", Wrapper(1, 2, x=3))
    print("  Child(1, 2)             :", Child(1, 2))

    print("\n" + "=" * 70)
    print("9. GOTCHAS DEMONSTRATED SAFELY")
    print("=" * 70)
    print("  mutable_tuple_gotcha(1,2):", mutable_tuple_gotcha(1, 2))
    try:
        dup_kwarg_demo(1, a=2)
    except TypeError as e:
        print("  duplicate kwarg         : TypeError ->", e)
    try:
        filter_kwargs_demo(**{1: "a"})
    except TypeError as e:
        print("  non-string kwarg key    : TypeError ->", e)
    print("  safe_unpack_gen()       :", safe_unpack_gen())

    print("\n" + "=" * 70)
    print("10. INTROSPECTION (inspect.signature)")
    print("=" * 70)
    sig = inspect.signature(full_signature)
    for name, param in sig.parameters.items():
        print(f"  {name:10} kind={param.kind}  default={param.default}")

    print("\n" + "=" * 70)
    print("ALL DEMOS COMPLETED SUCCESSFULLY")
    print("=" * 70)