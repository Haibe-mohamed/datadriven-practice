
import time


def make_timed(func):
  # MISSING SECTION 1
  def wrapper(*args):
    start = time.perf_counter()
    result = func(*args)
    end = time.perf_counter()
    elapsed = end - start

    print(f"{func.__name__} took {elapsed:.6f} seconds")

    return result

  return wrapper


@make_timed
def answer():
  return 42


@make_timed
def double(n):
  return n * 2


@make_timed
def add(x, y):
  return x + y


@make_timed
def greet(greeting, name):
  return greeting + name


@make_timed
def pair(a, b):
  return [a, b]


JOBS = {
  "answer": answer,
  "double": double,
  "add": add,
  "greet": greet,
  "pair": pair,
}


def run_timed(job, args=None):
  # MISSING SECTION 2
  if args is None:
    args = ()

  func = JOBS[job]
  return func(*args) 

print(run_timed("add", (3, 4)))
