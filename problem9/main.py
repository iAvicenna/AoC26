import numpy as np
from pathlib import Path
from time import time
from graph_tool.all import Graph
from graph_tool.topology import label_components

cwd = Path(__file__).parent.resolve()
part_to_s = {
  '|':2,
  '-':3,
  'F':5,
  '7':7,
  'L':11,
  'J':13
  }


dir_to_con = {
  "right":['7','-','J'],
  "left":['-','L','F'],
  "top":['|','F','7'],
  "bottom":['|','L','J']
  
  }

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
    data = list(map(list,map(str.strip, fp.readlines())))

  return np.array(data, dtype=object)

def calculate_time(grid):
  time = 0
  
  for key,val in part_to_s.items():
    if key not in grid:
      continue
    
    time += (((np.argwhere(grid==key)*np.array([1,1000])[None,:]).sum(axis=1)+1)*val).sum()

  return time

def get_nbs(grid, i, j):
  
  if j==0:
    left = None
  else:
    left = grid[i, j-1]
  
  if j == grid.shape[1]-1:
    right = None
  else:
    right = grid[i, j+1]
  
  if i==0:
    top = None 
  else:
    top = grid[i-1, j]
  
  if i == grid.shape[0]-1:
    bottom = None
  else:
    bottom = grid[i+1,j]
  
  return left, right, bottom, top
  
  
perm_to_conn = {
  (True, True, False, False) : '-',
  (True, False, False, True) : 'J',
  (True, False, True, False) : '7',
  (False, False, True, True) : '|',
  (False, True, False, True) : 'L',
  (False, True, True, False) : 'F'
  }
  
fill = list(perm_to_conn.values()) + ['#']

def connection(left, right, bottom, top):
  
  perm = tuple([left in dir_to_con["left"], 
                right in dir_to_con["right"], 
                bottom in dir_to_con["bottom"], 
                top in dir_to_con["top"]])
  
  if perm in perm_to_conn:
    return perm_to_conn[perm]
  
  blocked = [not perm[0] and left!='.', 
             not perm[1] and right!='.', 
             not perm[2] and bottom!='.',
             not perm[3] and top!='.' 
             ]
  
  perm = tuple([not x for x in blocked])
  
  return perm_to_conn.get(perm, None)
  
    
def one_pass(grid):
  
  nrows,ncols = grid.shape
  nchanges = 0
  for i in range(nrows):
    for j in range(ncols):
      
      if grid[i,j]=='#':
        continue
      
      left, right, bottom, top = get_nbs(grid, i, j)
      new = connection(left, right, bottom, top)
      
      nchanges += int(new != grid[i,j] and new is not None)
      
      grid[i,j] =  new or grid[i,j]
      
  return nchanges, grid


def grid_to_graph(grid):
  
  g = Graph(directed=False)
  s0,s1 = grid.shape
  
  for i0 in range(s0):
    for i1 in range(s1):
      i0_flat = np.ravel_multi_index([i0,i1], grid.shape)
      
      
      if grid[i0,i1] in dir_to_con["right"] and i1>0:
        i1_flat = np.ravel_multi_index([i0,i1-1], grid.shape)
        g.add_edge(i0_flat, i1_flat) 
        
      if grid[i0,i1] in dir_to_con["left"] and i1<s1-1:
        i1_flat = np.ravel_multi_index([i0,i1+1], grid.shape)
        g.add_edge(i0_flat, i1_flat) 
        
      if grid[i0,i1] in dir_to_con["top"] and i0>0:
        i1_flat = np.ravel_multi_index([i0-1,i1], grid.shape)
        g.add_edge(i0_flat, i1_flat) 
        
      if grid[i0,i1] in dir_to_con["bottom"] and i0<s0-1:
        i1_flat = np.ravel_multi_index([i0+1,i1], grid.shape)
        g.add_edge(i0_flat, i1_flat) 
      
    
  return g






@timing
def solve_problem1(file_name, problem_no):

  grid = parse_input(Path(cwd, file_name))
  nchanges = -1
  
  
  while nchanges != 0:
    nchanges, grid = one_pass(grid)  
    
  if problem_no==1:
    return calculate_time(grid)
  
  
  g = grid_to_graph(grid)
  ncomp = len(set(label_components(g)[1]))
  #cand = generate candidates(grid)
  breakpoint()
  sel = None
  dead_end = False
  
  breakpoint()
  while ncomp != 1 or 'X' in grid:
    
    print("place holder")
    
    # choose candidate
    # walk until the end
    # if 
    
    # walk until the end
    
    
    # if nchanges == 0 and problem_no==2:
      
    #   g = grid_to_graph(grid)
    #   nc = len(set(label_components(g)[1]))
      
      #if ncomp > 1 or 'o' in set(grid):
      # remove_selection(grid, cand, sel)
      
      #cand = find_candidates(grid)
      #sel = select_candidate(grid, cand)
      #nchanges = -1

      # if not '.' in set(grid):
      #    break
      
  
  breakpoint()
  return calculate_time(grid)

if __name__ == "__main__":
  # to do:
  # implement graph
  # implement candidates
  # select candidate run and see components and connections (atleast two Trues), 
  # if not eliminate etc keeping track of what is tried

  # assert solve_problem1("test_input1") == 290521
  # assert solve_problem1("test_input2") == 1853455
  
  # assert solve_problem1("input") == 8028864417
  
  solve_problem1("test_input1", 2)
