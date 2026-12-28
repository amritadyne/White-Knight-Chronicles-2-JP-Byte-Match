from fib import *; import itertools
T=[14,30,33,8,7,18,21,28,27,15]
base=[8,4,15,11,18,21,28,24,30,33]; push={11:[14],4:[7],24:[27]}
seen={}
for ks in itertools.product((-1,-2,-3),repeat=3):
  seen.setdefault(tuple(order(base,push,dict(zip((4,11,24),ks)))),[]).append(ks)
for o in seen: print(o,seen[o][:2])
# one or two extra cold blocks (90,91) at any place, or as extra pushes
for x in range(11):
  for y in range(x,12):
    for ks in itertools.product((-1,-2,-3),repeat=3):
      for two in (0,1):
        s=base[:]; s.insert(x,90)
        if two: s.insert(y,91)
        o=[b for b in order(s,push,dict(zip((4,11,24),ks))) if b<90]
        if o==T: print('extra',x,y if two else '-',ks)
