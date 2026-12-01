
from pathlib import Path
from time import time
from collections import Counter

cwd = Path(__file__).parent.resolve()


def timing(f):
  def wrap(*args, **kw):
    ts = time()
    result = f(*args, **kw)
    te = time()
    print(f"func{f.__name__} args: {args} took: {te-ts:.4f} sec")

    return result
  return wrap


def parse_input(file_path):
  with file_path.open("r") as fp:
    data = list(map(int, map(str.strip, fp.readlines())))

  return data

def pop_max(cdict):
  
  max_val =  max(cvals:=list(cdict.values()))
  max_key = list(cdict.keys())[cvals.index(max_val)]
  
  del cdict[max_key]
  
  return max_key


def pop_min(cdict):
  
  min_val =  min(cvals:=list(cdict.values()))
  min_key = list(cdict.keys())[cvals.index(min_val)]
  
  del cdict[min_key]
  
  return min_key

@timing
def solve_problem1(file_name, problem_no):

  ids = parse_input(Path(cwd, file_name))
  id_counts = Counter(ids)
  
  if problem_no == 1:
    return pop_max(id_counts)*pop_max(id_counts)*pop_max(id_counts)
  if problem_no == 2:
    return pop_min(id_counts)*pop_min(id_counts)*pop_min(id_counts)

if __name__ == "__main__":

  assert solve_problem1("test_input", 1) == 186276
  assert solve_problem1("input", 1) == 128108430
  assert solve_problem1("test_input", 2) == 193050
  assert solve_problem1("input", 2)==511511116