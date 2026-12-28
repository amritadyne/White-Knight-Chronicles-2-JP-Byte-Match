from fib import *; import itertools
T=[14,30,33,8,7,18,21,28,27,15]
def multi(s,r):
  for _ in range(r):
    h=H(); [h.ins(0,b) for b in s]; s=[h.ext() for _ in range(len(s))]
  return s
for perm in itertools.permutations((14,7,27)):
  for r in (1,2,3,4):
    o=multi([8,15,18,21,28,30,33]+list(perm),r); print(perm,r,o,'<<<' if o==T else '')
# positions of the three anywhere
import sys
al=[8,15,18,21,28,30,33]
for a in range(8):
  for b in range(9):
    for c in range(10):
      s=al[:]; s.insert(a,14); s.insert(b,7); s.insert(c,27)
      for r in (1,2,3):
        if multi(s,r)==T: print('HIT',s,r)
