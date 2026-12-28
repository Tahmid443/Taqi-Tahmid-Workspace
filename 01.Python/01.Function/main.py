"""
=====================================================================
 COMPLETE PYTHON FUNCTIONS DEMO
 Covers: definition, calling, parameters, returns, scope, LEGB,
 first-class functions, higher-order functions, lambdas, docstrings,
 recursion, built-ins, decorators, type hints, practical examples.
=====================================================================
"""

import time
from functools import lru_cache, partial, reduce
from typing import Callable


# ---------------------------------------------------------------------
# 1. BASIC DEFINITION & CALLING
# ---------------------------------------------------------------------
def greet() -> None:
    """Simplest function: no parameters, no return."""
    print("[1] Hello, world!")


# ---------------------------------------------------------------------
# 2. PARAMETERS & ARGUMENTS
# ---------------------------------------------------------------------
def describe(name: str, age: int) -> str:
    """Positional and keyword arguments."""
    return f"{name} is {age} years old"


def greet_with_default(name: str, greeting: str = "Hello") -> str:
    """Default parameter — must come after non-default ones."""
    return f"{greeting}, {name}"


def sum_all(*numbers: int) -> int:
    """*args collects extra positional arguments into a tuple."""
    return sum(numbers)


def show_info(**info) -> str:
    """**kwargs collects extra keyword arguments into a dict."""
    return ", ".join(f"{k}={v}" for k, v in info.items())


def connect(host: str, *, port: int = 8080, timeout: int = 5) -> str:
    """Keyword-only arguments after the bare '*'."""
    return f"Connecting to {host}:{port} (timeout={timeout}s)"


def full_signature(pos1, pos2, default=0, *args, kw_only=1, **kwargs):
    """Shows the correct parameter order rule."""
    return {
        "pos1": pos1, "pos2": pos2, "default": default,
        "args": args, "kw_only": kw_only, "kwargs": kwargs,
    }


# ---------------------------------------------------------------------
# 3. RETURN VALUES (single, multiple, early exit, implicit None)
# ---------------------------------------------------------------------
def min_max(nums: list[int]) -> tuple[int, int]:
    """Multiple values returned as a tuple."""
    return min(nums), max(nums)


def check_sign(x: int) -> str:
    """Early return exits immediately."""
    if x < 0:
        return "negative"
    return "non-negative"


def no_return():
    """No return statement -> returns None."""
    pass


# ---------------------------------------------------------------------
# 4. MUTABLE DEFAULT TRAP (bad vs good)
# ---------------------------------------------------------------------
def append_bad(item, lst=[]):          # BAD: shared mutable default
    lst.append(item)
    return lst


def append_good(item, lst=None):       # GOOD: None sentinel
    if lst is None:
        lst = []
    lst.append(item)
    return lst


# ---------------------------------------------------------------------
# 5. SCOPE, LEGB, global & nonlocal
# ---------------------------------------------------------------------
x_global = "global"

def scope_demo():
    """Demonstrates LEGB resolution."""
    x_global = "enclosing"

    def inner():
        x_global = "local"
        return x_global

    return inner(), x_global

counter = 0
def increment():
    """'global' lets us modify a module-level name."""
    global counter
    counter += 1
    return counter

def make_counter():
    """'nonlocal' lets inner modify an enclosing function's name."""
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner


# ---------------------------------------------------------------------
# 6. FIRST-CLASS & HIGHER-ORDER FUNCTIONS
# ---------------------------------------------------------------------
def shout(text: str) -> str:
    return text.upper()

def whisper(text: str) -> str:
    return text.lower()

def speak(text: str, style: Callable[[str], str]) -> str:
    """Higher-order: takes a function as an argument."""
    return style(text)

def make_multiplier(n: int) -> Callable[[int], int]:
    """Higher-order: returns a function (closure)."""
    def multiply(x: int) -> int:
        return x * n
    return multiply


# ---------------------------------------------------------------------
# 7. LAMBDA FUNCTIONS
# ---------------------------------------------------------------------
square = lambda x: x ** 2


# ---------------------------------------------------------------------
# 8. RECURSION
# ---------------------------------------------------------------------
def factorial(n: int) -> int:
    """Recursive factorial with base case."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# ---------------------------------------------------------------------
# 9. BUILT-INS: map, filter, sorted, reduce, partial, lru_cache
# ---------------------------------------------------------------------
@lru_cache(maxsize=None)
def fib(n: int) -> int:
    """Memoized Fibonacci — fast thanks to lru_cache."""
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


# ---------------------------------------------------------------------
# 10. DECORATORS
# ---------------------------------------------------------------------
def timer(func: Callable) -> Callable:
    """Decorator that measures execution time."""
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"    [timer] {func.__name__} took {elapsed:.4f}s")
        return result
    wrapper.__name__ = func.__name__
    return wrapper


@timer
def slow_add(a: int, b: int) -> int:
    time.sleep(0.1)
    return a + b


# ---------------------------------------------------------------------
# 11. PRACTICAL EXAMPLES
# ---------------------------------------------------------------------
def get_positive_int(value) -> int:
    """Validated conversion; raises on bad input."""
    try:
        n = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"{value!r} is not a number")
    if n <= 0:
        raise ValueError("must be positive")
    return n


def compose(f: Callable, g: Callable) -> Callable:
    """Return f(g(x))."""
    return lambda x: f(g(x))


def word_count(text: str) -> dict[str, int]:
    """Count words, stripping punctuation."""
    counts: dict[str, int] = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


# =====================================================================
# DEMO / TEST RUNNER
# =====================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("1. BASIC DEFINITION & CALLING")
    print("=" * 70)
    greet()

    print("\n" + "=" * 70)
    print("2. PARAMETERS & ARGUMENTS")
    print("=" * 70)
    print("positional       :", describe("Alice", 30))
    print("keyword          :", describe(age=30, name="Alice"))
    print("default          :", greet_with_default("Bob"))
    print("default override :", greet_with_default("Bob", "Hi"))
    print("*args            :", sum_all(1, 2, 3, 4, 5))
    print("**kwargs         :", show_info(name="Alice", age=30, city="NY"))
    print("keyword-only     :", connect("example.com", port=443))
    print("full signature   :", full_signature(
        1, 2, 3, 4, 5, kw_only=99, extra="x"))

    print("\n" + "=" * 70)
    print("3. RETURN VALUES")
    print("=" * 70)
    low, high = min_max([3, 1, 5, 2])
    print(f"min_max unpacked : low={low}, high={high}")
    print("early return     :", check_sign(-5), "|", check_sign(5))
    print("implicit None    :", no_return())

    print("\n" + "=" * 70)
    print("4. MUTABLE DEFAULT TRAP")
    print("=" * 70)
    print("bad  (1st call)  :", append_bad(1))
    print("bad  (2nd call)  :", append_bad(2), "  <- shared list leaked!")
    print("good (1st call)  :", append_good(1))
    print("good (2nd call)  :", append_good(2), "  <- fresh list each time")

    print("\n" + "=" * 70)
    print("5. SCOPE, LEGB, global & nonlocal")
    print("=" * 70)
    local, enclosing = scope_demo()
    print(f"LEGB demo        : inner={local!r}, outer={enclosing!r}")
    print("global increment :", increment(), increment(), increment())
    c = make_counter()
    print("nonlocal counter :", c(), c(), c())

    print("\n" + "=" * 70)
    print("6. FIRST-CLASS & HIGHER-ORDER FUNCTIONS")
    print("=" * 70)
    print("pass function    :", speak("Hello", shout), "|",
                                 speak("Hello", whisper))
    double = make_multiplier(2)
    triple = make_multiplier(3)
    print("closure          :", double(5), triple(5))

    print("\n" + "=" * 70)
    print("7. LAMBDA FUNCTIONS")
    print("=" * 70)
    nums = [1, 2, 3, 4, 5]
    print("square(4)        :", square(4))
    print("map lambda       :", list(map(lambda x: x * 2, nums)))
    print("filter lambda    :", list(filter(lambda x: x % 2 == 0, nums)))
    print("sorted by len    :",
          sorted(["banana", "kiwi", "apple"], key=lambda s: len(s)))
    print("reduce           :", reduce(lambda a, b: a + b, nums))
    add_ten = partial(lambda a, b: a + b, 10)
    print("partial          :", add_ten(5))

    print("\n" + "=" * 70)
    print("8. RECURSION & MEMOIZATION")
    print("=" * 70)
    print("factorial(5)     :", factorial(5))
    start = time.perf_counter()
    print("fib(50)          :", fib(50),
          f"(cached, {time.perf_counter() - start:.4f}s)")

    print("\n" + "=" * 70)
    print("9. DECORATORS")
    print("=" * 70)
    print("slow_add(2, 3)   :", slow_add(2, 3))

    print("\n" + "=" * 70)
    print("10. PRACTICAL EXAMPLES")
    print("=" * 70)
    print("positive int     :", get_positive_int("42"))
    try:
        get_positive_int("-3")
    except ValueError as e:
        print("validation error :", e)

    h = compose(lambda x: x * 2, lambda x: x + 1)
    print("compose(3)       :", h(3))   # double(4) = 8

    print("word_count       :", word_count("The cat and the dog. The cat!"))
    print("docstring sample :", describe.__doc__)

    print("\n" + "=" * 70)
    print("ALL DEMOS COMPLETED SUCCESSFULLY")
    print("=" * 70)