import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n583 import *
from concurrent.futures import ThreadPoolExecutor
def f(q):
  k,m=q; o=comp(sy,w(k,m),['-O2']); return (k,m,len(o),sum(x.startswith('bl') for x in o))
Q=[(k,m) for m in (2,4,7) for k in (50,150,400,900)]
with ThreadPoolExecutor(4) as ex: print(list(ex.map(f,Q)))
