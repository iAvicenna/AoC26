
from pathlib import Path
from time import time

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


def rearrange_code(code, code_pos, mark_pos, marks):
  
  cur_mark = marks[mark_pos]
  rem_code = code[code_pos+1:]
  if cur_mark in rem_code:
    ind = rem_code.index(cur_mark)
    rem_code = [cur_mark] + rem_code[:ind] + rem_code[ind+1:]
  elif cur_mark not in rem_code:
    for next_mark in set(marks).difference([cur_mark]):
      if next_mark in rem_code:
        ind = rem_code.index(next_mark)
        rem_code = [next_mark] + rem_code[:ind] + rem_code[ind+1:]
        break
    
  return code[:code_pos+1] + rem_code
    

@timing
def solve_problem1(file_name, problem_no):
  code = parse_input(Path(cwd, file_name))
  
  cur_pos = 0
  code_pos = 0
  marks = "roygbv"
  travel_dist = 0
  
  while code_pos < len(code):
    
    if problem_no==2:
      code = rearrange_code(code, code_pos, cur_pos, marks)
    
    inst = code[code_pos]
    
    next_pos = marks.index(inst)
    if next_pos>cur_pos:
      travel_dist += next_pos - cur_pos
    else:
      travel_dist += next_pos + len(marks) - cur_pos
    
    cur_pos = next_pos
    code_pos += 1
    
  print(code)
  return travel_dist
      
    
    

if __name__ == "__main__":

  # assert solve_problem1("test_input1", 1) == 11
  # assert solve_problem1("test_input2", 1) == 30
  # assert solve_problem1("test_input3", 1) == 35
  # assert solve_problem1("test_input4", 1) == 16
  
  # assert solve_problem1("input1", 1) == 3604
  
  # assert solve_problem1("test_input5", 2) == 32
  print(solve_problem1("test_input6", 2))
  #assert solve_problem1("test_input6", 2) == 103