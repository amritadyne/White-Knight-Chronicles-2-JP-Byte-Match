import l3; from l3 import *
import l8,l9
from l7 import tm
from pure import pure
F.clear()
x='00b0ca50'
l3.FI['p']='Nd* find(const Bf& k) { Nd* w = lb(k); Nd* r = h; if (w != h && !lt(k.p, w->k.p)) r = w; return r; }'
l3.FI['q']='Nd* find(const Bf& k) { Nd* w = lb(k); if (w != h) { if (lt(k.p, w->k.p)) w = h; } return w; }'
l3.FI['r']='Nd* find(const Bf& k) { Nd* w = lb(k); if (w != h && lt(k.p, w->k.p)) return h; return w; }'
for c in (1,2,5,6,7,8,10,12):
  for f in 'abepqr':
   for g in 'CF':
    s=pure(tm(mk(x,c,f,'0',g),3))
    F.setdefault(x,[]).append(('%d%s%s'%(c,f,g),s))
    F[x].append(('%d%s%sh'%(c,f,g),s.replace('w == h','h == w')))
flags(['-O3'])
if __name__=='__main__':
  for x in F: go(x,F[x],14,60)
