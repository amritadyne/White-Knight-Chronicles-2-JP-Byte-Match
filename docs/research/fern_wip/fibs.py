from fib import *; import random,sys
random.seed(1)
T=[14,30,33,8,7,18,21,28,27,15]
def sim(ev,push,keys):
  h=H()
  for b in ev:
    if keys.get(b,0)<0: h.ins(-.5,b); h.dec(b,keys[b])
    else: h.ins(0,b)
  q=H()
  while h.n:
    b=h.ext()
    if keys.get(b,0)<0:
      for c in push.get(b,()): q.ins(0,c)
    else: q.ins(0,b)
  o=[]
  while q.n: o.append(q.ext())
  return o
base=[8,4,15,11,18,21,28,24,30,33]
