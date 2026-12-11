import math
from pathlib import Path
from time import time

cwd = Path(__file__).parent.resolve()


'''
Could not crack part2 solution so finally checked 
https://programming.dev/post/60487572 which given 
an index between the desired range traces back to the original
seed to get the letter.
'''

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
    data = list(map(str.strip, fp.readlines()))

  seed = data[0].split(' ')[-1]
  start = int(data[1].split(' ')[-1])-1
  end = start + int(data[2].split(' ')[-1]) 
  
  return seed,start,end
  

def extend(seed, cycle, clipped):
  
  i0 = cycle - clipped
  i1 = 2*cycle - clipped + 1
  return seed + seed[i0:i1][::-1]


def get_step_from_index(y, c):
    return math.floor(-0.5 + math.sqrt(0.25 + 2*y - 2*c))

def get_prev_index(y, c):
    step = get_step_from_index(y, c)
    return (step*step + 5*step + 2*c - 2*y) // 2

# Keep jumping back to where this letter was copied from until we're inside the original seed
def get_letter_at(i, seed):
    
    while i >= len(seed):
        i = get_prev_index(i, len(seed))
    
    return seed[i]

# Generate the password by retrieving each letter at the required indices.


@timing
def solve_problem(file_name, problem_no):
  seed, start, end = parse_input(Path(cwd, file_name))
  
  if problem_no == 2:
    start += 100000000000000
    end += 100000000000000
    
  
  return ''.join(get_letter_at(i, seed) for i in range(start, end))




if __name__ == "__main__":

  assert solve_problem("test_input", 1) == 'dceacbed'
  assert solve_problem("input", 1) == 'qvbdtwnjwqjdtwqv'
  
  assert solve_problem("test_input", 2) == 'edebcaac'
  assert solve_problem("input", 2) == 'vbwtwnjvbdtqwnjv'
