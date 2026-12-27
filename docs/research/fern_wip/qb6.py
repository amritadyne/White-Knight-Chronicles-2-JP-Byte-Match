import qb1,itertools,re
from qb1 import *
F.clear(); L=[]
ST='struct Ls { Op* h; Ls() : h(0) {} void ps(Op* o) { o->nx = h; h = o; } bool e() const { return h == 0; } };\n'
c0=dict(I=None,C=C[41],Z='bool z = can == 0;',U='unlikely(!z)')
C2=[C[41],C[41].replace('if (pri != old || bd < d || hd == best) { best = pp; bd = d; }','if (pri != old) { best = pp; bd = d; } else if (bd < d || hd == best) { best = pp; bd = d; }')]
for o in itertools.permutations('ptbcdn'):
  if o.index('p')>o.index('c'): continue
  for k in range(4):
    for ci in C2:
      x=g(dict(c0,I=' '.join(pa[q] for q in o),C=ci))
      i=x.rindex('void f(T* t)'); H1,b=x[:i],x[i:]
      if k==0: b=b.replace('Op* can = 0;','Op* can[1] = { 0 };').replace('o->nx = can; can = o;','o->nx = can[0]; can[0] = o;').replace('can == 0','can[0] == 0').replace('fn_00ad54e4(t, can)','fn_00ad54e4(t, can[0])')
      if k==1: b=b.replace('Op* can = 0;','Ls can;').replace('*pp = o->nx; o->nx = can; can = o;','*pp = o->nx; can.ps(o);').replace('can == 0','can.e()').replace('fn_00ad54e4(t, can)','fn_00ad54e4(t, can.h)')
      if k==2: b=b.replace('Op* can = 0;','Op* can[1]; can[0] = 0;').replace('o->nx = can; can = o;','o->nx = can[0]; can[0] = o;').replace('can == 0','can[0] == 0').replace('fn_00ad54e4(t, can)','fn_00ad54e4(t, can[0])')
      if k==3: b=b.replace('Op* can = 0;','Ls can;').replace('*pp = o->nx; o->nx = can; can = o;','*pp = o->nx; o->nx = can.h; can.h = o;').replace('can == 0','can.h == 0').replace('fn_00ad54e4(t, can)','fn_00ad54e4(t, can.h)')
      L.append(H1+ST+b)
if __name__=='__main__':
  random.seed(1); random.shuffle(L); add(a,L[:1500]); run(1500)
