from itertools import product
from pathlib import Path
from time import time
import functools

import numpy as np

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

  
  return [x.replace('[','').replace(']','') for x in data[0].split('] [')]


def is_mult_div(x,y):
  
  return ('*' in x[0] and '/' in y[0]) or ('*' in y[0] and '/' in x[0])

def order_and_simplify_instructions(instructions):
  
  ordered = []
  i = 0
  while i < len(instructions)-1:
    
    if instructions[i][0].isnumeric() and len(instructions[i])==1 and instructions[i+1] =='bksp':
      i = i+1
    else:
      ordered.append(instructions[i])
      
    i += 1

  if i == len(instructions)-1:
    ordered.append(instructions[i])

  return ';'.join(ordered)


def apply(x, op):
  
  if op=='':
    return x
  elif op[0]=='*':
    res = int(np.floor(x * float(op[1:])))
  elif op[0]=='/':
    res = int(np.floor(x / float(op[1:])))
  elif op[0].isnumeric() and len(op)==1:
    res = int(str(x) + op)
  elif op[1:3] == '->':
    res = int(str(x).replace(op[0], op[-1]))
  elif op == 'oct':
    assert int(x) == x
    res = int(oct(int(x))[2:])
  elif op == 'bksp':
    if len(str(x)) == 1:
      return 0
    return int(str(x)[:-1])

  if len(str(res))>4:
    return x
  
  return res

@functools.cache
def apply_instr(x, insts):
  
  if len(insts)>4:
    return apply_instr(apply_instr(x, insts[:-1]), insts[-1:])
  
  xnew = x
  for op in insts:
    try:
      xnew = apply(xnew, op)
    except:
      breakpoint()
    
  return int(float(xnew))

@timing
def solve_problem1(file_name, problem_no):

  instructions = parse_input(Path(cwd, file_name))
  
  
  if problem_no == 1:
    reach = set([apply_instr(0, insts) for insts in product(instructions, repeat=3)])

    return sum(reach)
  
  
  if problem_no == 2:
    
    reach = set([])
    sum_reach = 0
    unique_insts = []
    i = 1
    
    while True:
    
      if i==1:
        instruction_tuple = list(product(instructions, repeat=i))
      else:
        instruction_tuple = [tuple(list(x) + [y]) for x,y in product(unique_insts, instructions)]
      
      results = [apply_instr(0, insts) for insts in instruction_tuple]
    
      reach =  reach.union(set(results))
      if sum_reach == sum(reach):
        return sum_reach
      else:
        sum_reach = sum(reach)
      
      unique_insts = list({y:x for x,y in zip(instruction_tuple, results)}.values())
      i += 1
  
    return sum(reach)
  

if __name__ == "__main__":

  assert solve_problem1("test_input", 1) == 4268
  assert solve_problem1("input1", 1) == 25836
  
  assert solve_problem1("test_input", 2) == 35332647
  assert solve_problem1("input1", 2) == 38417765
