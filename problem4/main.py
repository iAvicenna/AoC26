
from pathlib import Path
from time import time
from itertools import combinations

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
    data = list(map(str.strip, fp.readlines()))

  return data

def find_instruction(label):
  
  if len(set(label).difference(['r','o','y','g','b','v','?']))!=0:
    raise ValueError(f"bad label {label}")
  
  chrs = set(label).difference(['?'])
  ins_len = len(chrs)
  
  if ins_len==0:
    return 'r'
  
  while True:
    
    inst = ['?' for _ in range(ins_len)]
    collapse = False
    
    for indc,c0 in enumerate(chrs):
      ps = set([indp%ins_len for indp,c1 in enumerate(label) if c1==c0])
      for p in ps:
        if inst[p] != '?':
          collapse = True
          break
        
        inst[p] = c0
        
      if collapse:
        break
      
    ins_len += 1
    if not collapse: 
      return ''.join(inst)
    

@timing
def solve_problem1(file_name, problem_no):

  labels = parse_input(Path(cwd, file_name))
  cost = 0
  
  if problem_no==2:
    labels = [''.join(labels)]
    
  
  for label in labels:
    cost += len(find_instruction(label))

  return cost

if __name__ == "__main__":

  assert solve_problem1("test_input1",1) == 16
  
  assert solve_problem1("input1",1) == 8078
  
  assert solve_problem1("test_input2",2) == 16
  
  assert solve_problem1("input1",2) == 1857
