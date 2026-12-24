from mab import *; F.clear()
import mi2; F.clear()
from mam import main
import itertools as it
XU=mi2.XU; EN=mi2.EN; KK=mi2.KK
P=[]
st=('p->a = 25;','p->b = 16;','p->v.v = Q;','p->u.s.e = id + 9;','p->u.s.d = 0;','p->u.s.c = 0;')
for o in it.permutations(st):
  if o.index('p->u.s.d = 0;')<o.index('p->u.s.c = 0;'): continue
  for pre,q in (('void* w = fn_00b5b3b0(a, k->ix); ','*(V4*)w'),('','*(V4*)fn_00b5b3b0(a, k->ix)')):
    if not pre and o[0]!='p->v.v = Q;': continue
    for id_ in ('u32',):
     b='{ %s id = k->id; if (mask & (1 << id)) continue; %s%s c++; }'%(id_,pre,' '.join(o).replace('p->','p[c].').replace('Q',q))
     P.append(XU+KK+'void f(H* h, void* a, void* b, u32 mask) { Tb* t = fn_00b5b350(a, b); K* k = fn_00b5b394(a, t); Pk* p = (Pk*)fn_00c62684(h, t->n * 32); int c = 0; for (u32 i = 0; i < t->n; i++, k++) %s %s }'%(b,(EN[1]%0).replace('+ 0','+ c * 32')))
C('00b02894','P1HPvS1_j',*P)
if __name__=='__main__': main()
