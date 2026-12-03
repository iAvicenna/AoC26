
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
    data = fp.readlines()[0]

  return list(data)


def rearrange_code(code, marks):
  
  new_code = []
  code_mark_counter = Counter(code)
  
  while len(code_mark_counter)>0:
    source_index = marks.index('r')
    for ind_mark in range(source_index,source_index-len(marks),-1):
      ind_mark = ind_mark%len(marks)
      if (m:=marks[ind_mark]) in code_mark_counter:
        new_code += [m for _ in range(code_mark_counter[m])]
        del code_mark_counter[m]
  
  return new_code
    

@timing
def solve_problem1(file_name, problem_no):
  code = parse_input(Path(cwd, file_name))
  
  cur_pos = 0
  code_pos = 0
  marks = "roygbv"
  travel_dist = 0
  
  if problem_no==2:
    code = rearrange_code(code, marks)
    
  
  while code_pos < len(code):
    
    inst = code[code_pos]
    next_pos = marks.index(inst)
    
    if next_pos>cur_pos:
      travel_dist += next_pos - cur_pos
    else:
      travel_dist += next_pos + len(marks) - cur_pos
    
    cur_pos = next_pos
    code_pos += 1
    
    
  return travel_dist
      
    

if __name__ == "__main__":

  assert solve_problem1("test_input1", 1) == 11
  assert solve_problem1("test_input2", 1) == 30
  assert solve_problem1("test_input3", 1) == 35
  assert solve_problem1("test_input4", 1) == 16
  
  assert solve_problem1("input1", 1) == 3604
  
  
  assert solve_problem1("test_input5", 2) == 32
  assert solve_problem1("test_input6", 2) == 33
  assert solve_problem1("test_input7", 2) == 103
  
  assert solve_problem1("input1", 2) == 5965