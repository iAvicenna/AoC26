
from pathlib import Path
from time import time

import numpy as np
from sympy import Eq, solve
from sympy.parsing.sympy_parser import (
    parse_expr, standard_transformations, implicit_multiplication_application
)

cwd = Path(__file__).parent.resolve()
transformations = standard_transformations + (implicit_multiplication_application,)

def timing(f):
  def wrap(*args, **kw):
    ts = time()
    result = f(*args, **kw)
    te = time()
    print(f"func{f.__name__} args: {args} took: {te-ts:.4f} sec")

    return result
  return wrap


def parse_eq(eq_str, eqs):
  lhs, rhs = eq_str.split('=')
  eqs.append(Eq(parse_expr(lhs, transformations=transformations),
                parse_expr(rhs, transformations=transformations)))

  return eqs

def parse_input(file_path):
  with file_path.open("r") as fp:
    data = list(map(str.strip, fp.readlines()))

  return data


def parse_between(parts, eqx, eqy, known):
  key1 = parts[0]
  key2 = parts[-3]
  key3 = parts[-1]
  
  if all(key in known for key in [key1,key2,key3]):
    return eqx, eqy
  
  
  expr1 = f"2*{key1}_x = {key2}_x + {key3}_x"
  expr2 = f"2*{key1}_y = {key2}_y + {key3}_y"
  
  for key in [key1,key2,key3]:
    if key in known:
      expr1 = expr1.replace(f"{key}_x", str(int(known[key][0])))
      expr2 = expr2.replace(f"{key}_y", str(int(known[key][1])))
    
  eqx = parse_eq(expr1, eqx)
  eqy = parse_eq(expr2, eqy)
  
  return eqx, eqy
  
    
def parse_from(parts, eqx, eqy, known):
  
  key1 = parts[0]
  key2 = parts[-1]
  dif = np.array([int(x) for x in parts[2].split(',')])
  
  if all(key in known for key in [key1,key2]):
    return eqx, eqy
  
  expr1 = f"{key1}_x = {key2}_x + {int(dif[0])}"
  expr2 = f"{key1}_y = {key2}_y + {int(dif[1])}"
  
  for key in [key1,key2]:
    if key in known:
      expr1 = expr1.replace(f"{key}_x", str(int(known[key][0])))
      expr2 = expr2.replace(f"{key}_y", str(int(known[key][1])))
  
  
  eqx = parse_eq(expr1, eqx)
  eqy = parse_eq(expr2, eqy)
  
  return eqx, eqy

def parse_at(parts, eqx, eqy, known):
  
  key0 = parts[0]
  val0 = parts[-1].split(',')[0]
  val1 = parts[-1].split(',')[1]
  
  if key0 in known:
    return eqx, eqy
  
  expr1 = f"{key0}_x = {val0}"
  expr2 = f"{key0}_y = {val1}"

  eqx = parse_eq(expr1, eqx)
  eqy = parse_eq(expr2, eqy)
  
  return eqx, eqy


def parse_inst(command, eqx, eqy, known):

  parts = command.split(' ')
  
  if parts[2] == 'at':
    eqx, eqy = parse_at(parts, eqx, eqy, known)
  if parts[2] == 'between':
    eqx, eqy = parse_between(parts, eqx, eqy, known)
  if parts[3] == 'from':
    eqx, eqy = parse_from(parts, eqx, eqy, known)
      

def solve_between(parts, known):
  key1 = parts[0]
  key2 = parts[-3]
  key3 = parts[-1]
  
  if key2 in known and key3 in known:
    known[key1] = (known[key2] + known[key3])/2
  if key1 in known and key2 in known:
    known[key3] = known[key2] + 2*(known[key1]-known[key2])
  if key1 in known and key3 in known:
    known[key2] = known[key3] - 2*(known[key3]-known[key1])
    
    
def solve_from(parts, known):
  
  key1 = parts[0]
  key2 = parts[-1]
  dif = np.array([int(x) for x in parts[2].split(',')])
  
  if key2 in known:
    known[key1] = known[key2] + dif
  if key1 in known:
    known[key2] = known[key1] - dif

def solve_inst(command, known):

  parts = command.split(' ')
  
  if parts[2] == 'at':
    known[parts[0]] = np.array([int(x) for x in parts[-1].split(',')])
  if parts[2] == 'between':
    solve_between(parts, known)
  if parts[3] == 'from':
    solve_from(parts, known)
      

@timing
def solve_problem(file_name, problem_no):

  instructions = parse_input(Path(cwd, file_name))
  n = 0
  known = {}
  if problem_no == 1:
    key = "SHOVEL"
  elif problem_no == 2:
    key = "X"


  # first pass solves the easy ones
  # such as A + B = C where atleast two are determined etc
  while True:
    if n%len(instructions)==0:
      prev_len = len(known)
    solve_inst(instructions[n%len(instructions)], known)
    
    if (n%len(instructions))==len(instructions)-1 and len(known) == prev_len:
      break
    
    n += 1

  # if easy pass already solves the required (problem 1) return.
  if key in known:
    return known[f"{key}"][0], known[f"{key}"][1]

  # if not then symbolic comp.
  eqx, eqy = [], []
  for ind0,inst in enumerate(instructions):
    parse_inst(inst, eqx, eqy, known)
  
  sol_x = {str(x):y for x,y in solve(eqx, dict=True)[0].items()}
  sol_y = {str(x):y for x,y in solve(eqy, dict=True)[0].items()}
  
  return sol_x[f"{key}_x"], sol_y[f"{key}_y"]


if __name__ == "__main__":

  assert solve_problem("test_input1", 1) == (10185, 13797)
  assert solve_problem("input", 1) == (16570, 19483)
  
  assert solve_problem("input", 2) == (19764, 17662)