from alt import *
import itertools
s=src('00af7d1c'); pre=s[:s.index('\nvoid f(')]; V=[]
for a,b in (('n','v'),('n2','v2'),('n','v2'),('n2','v')):
 for p in itertools.permutations((0,4,8,12)):
  hd=''.join('p->m_%d = 0; '%k for k in p)
  bd=''.join('%s(&p->m_%d); '%(b if k in (32,84,96,108) else a,k) for k in (16,24,32,44,52,60,68,76,84,96,108,120))
  for x in (hd+bd,bd+hd): V.append(pre+'\nvoid f(Fx* p) { %s }\n// as ._Z1fP2Fx 00af7d1c\n'%x)
run('00af7d1c',V,1500)
