from pathlib import Path
from time import time

import numpy as np
from graph_tool.all import Graph, shortest_distance
from scipy.linalg import orthogonal_procrustes
from scipy.linalg import svd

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

def get_vertices(connections):
  
  vertices = [x.split('-')[0] for x in connections] +\
    [y for x in connections for y in x.split('-')[1].split(',')]
  
  return sorted(set(vertices))


def add_edges(g, connections):
  vertices = get_vertices(connections)
  [g.add_vertex() for _ in range(len(vertices))]
  for c in connections:
    source = c.split('-')[0]
    targets = c.split('-')[1].split(',')
    [g.add_edge(int(source)-1, int(target)-1) for target in targets]
  
  
  delete = [v for v in g.vertices() if v.out_degree()==0]
  g.remove_vertex(delete)
  
  return g


def get_corner_coords(g):
  
  corners = [v for v in g.vertices() if v.out_degree()==2]
  side_len = int(np.sqrt(len(g)))
  cds = [shortest_distance(g,c1,corners[0]) for c1 in corners]
  nbs = [ind for ind,cd in enumerate(cds) if cd==side_len-1]
  diag = [ind for ind,cd in enumerate(cds) if cd>side_len-1]
  corner_coords = [[0,0],None,None,None]
  corner_coords[nbs[0]] = [side_len-1,0]
  corner_coords[nbs[1]] = [0,side_len-1]
  corner_coords[diag[0]] = [side_len-1, side_len-1]
  
  return corners, corner_coords


def nice_embed(g):
    '''
    find distances to corners for each point.
    if coordinates of a point is (x1,y1) and len - x1 = x2, len - y1 = y2
    then four distances giving four equations and x1 + x2 = y1 + y2 can 
    be solved for x1,x2
    '''
    
    corners, corner_coords = get_corner_coords(g)
    l = int(np.sqrt(len(g))) - 1
    
    corner_distances = [[shortest_distance(g, v, corner) for corner in corners]
                        for v in g.vertices()]
    
    coords = []
    
    ind0 = corner_coords.index([0,0])
    ind1 = corner_coords.index([l,0])
    ind2 = corner_coords.index([0,l])
    ind3 = corner_coords.index([l,l])
    
    for cd in corner_distances:
      x1 = (3*cd[ind0] - 2*cd[ind1] + cd[ind3])/4
      y1 = (3*cd[ind0] - 2*cd[ind2] + cd[ind3])/4
      coords.append([x1,y1])
    
    return np.array(coords)

    
def procrustes_transformation(A, B, reflection=True, scale=True):
   """Return transformation that best maps A to B"""
   a, b = A.mean(0), B.mean(0)
   A0, B0 = A - a, B - b
   U, S, Vt = svd(A0.T @ B0)
   D = np.eye(A.shape[1])
   if not reflection and np.linalg.det(U @ Vt) < 0:
       D[-1, -1] = -1  
   R = U @ D @ Vt
   s = (S * np.diag(D)).sum() / (A0 ** 2).sum() if scale else 1.0
   
   t = b - s * a @ R 
   return lambda x:  np.round(s*x@R + t).astype(int)
   


@timing
def solve_problem(file_name, problem_no):

  connections = parse_input(Path(cwd, file_name))
  g = add_edges(Graph(directed=False), connections)

  if problem_no==1:  
    corners = [v for v in g.vertices() if v.out_degree()==2]
  
    for v in g.vertices():
      corner_dists = [shortest_distance(g, v, corner) for corner in corners]
      if len(set(corner_dists))==1:
        return int(str(v))+1
    

  if len(g)>9:
    coords = np.array([[47,30], [29,59],[56,35]])
    ind = len(g)-1
  else:
    coords = np.array([[11,20], [10,22], [12,20]])
    ind = 6
  
  X = nice_embed(g)
  T = procrustes_transformation(X[[0,1,2],:], coords)

  return tuple(T(X)[ind,:])
  


if __name__ == "__main__":
  assert solve_problem("test_input",1) == 6
  assert solve_problem("input",1) == 680

  assert solve_problem("test_input",2) == (12,22)
  assert solve_problem("input",2) == (31,49)