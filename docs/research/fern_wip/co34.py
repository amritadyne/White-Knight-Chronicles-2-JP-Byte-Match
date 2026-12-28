import sys; sys.argv=['x','1','0']
from co33 import *
def mk33(p):
  st=random.choice; q=iter([p[k] for k in ('a','q','e','t','lo','o','r','d','ap','xe','ft','ln','f')])
  random.choice=lambda *_: next(q)
  try: return gen()[0]
  finally: random.choice=st
