
from pathlib import Path
from time import time
from scipy.signal import convolve, fftconvolve, convolve2d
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
    data = map(str.strip, fp.readlines())

  return np.array([list(map(lambda x: 0 if x=='.' else 1, row)) for row in data])


def rotate_kernel(kernel):
  
  nrot, s, _ = kernel.shape
  
  for i in range(1, nrot):
    kernel[i, :, :] = 0
    kernel[i, 0, 0+i] = kernel[i, i, s-1] = kernel[i, s-1-i, 0] = kernel[i, s-1, s-1-i] = 1

  return kernel

@timing
def solve_problem(file_name, problem_no):

  tree_map = parse_input(Path(cwd, file_name))
  max_side = min(tree_map.shape)
  nsquares = 0
  
  for s in range(2, max_side+1):
    
    if problem_no == 1:
      kernel = np.zeros((1,s,s))
      kernel[0,0,0] = kernel[0,0, s-1] = kernel[0,s-1, 0] = kernel[0,s-1, s-1] = 1
    else:
      kernel = np.zeros((s-1,s,s))
      kernel[0,0,0] = kernel[0, 0, s-1] = kernel[0, s-1, 0] = kernel[0, s-1, s-1] = 1
      kernel = rotate_kernel(kernel)
      
    c = np.round(fftconvolve(tree_map[None], kernel, mode='valid', axes=(1, 2))).astype(int)
    nsquares += np.count_nonzero(c==4).sum()
    
  return nsquares
  
  

if __name__ == "__main__":

  assert solve_problem("test_input1", 1) == 5
  assert solve_problem("test_input2", 1) == 30
  assert solve_problem("test_input3", 1) == 2

  assert solve_problem("input",1 ) == 264
  
  assert solve_problem("test_input4", 2) == 1
  assert solve_problem("test_input5", 2) == 196
  
  assert solve_problem("input",2 ) == 941