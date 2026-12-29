import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
from concurrent.futures import ThreadPoolExecutor
s=open('build/heron/uk/000df660.cpp').read()
A=['s->k376 = s->k372;','s->k392 = 0;','s->k388 = 1;','s->k380 = 0;','s->k384 = 0;','s->k396 = 0;']; o=' '.join(A); assert o in s
b=99999
with ThreadPoolExecutor(3) as ex:
  J=[s.replace(o,' '.join(p)) for p in itertools.permutations(A)]
  for z,v in zip(J,ex.map(ns,J)):
    if v<b: b=v; print(v,flush=True); open('/tmp/claude-0/s/xp.cpp','w').write(z)
    if v==0: import os; open('build/heron/uk/000df660.cpp','w').write(z); os._exit(0)
