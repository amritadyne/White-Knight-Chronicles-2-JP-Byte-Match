import mh6; from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
X=mh6.X; EN=mh6.EN; XU=mh6.XU
F['00b030b0']=[(k+q[:3]+str(i),s.replace('p->a = 19; p->b = z; p->u.s.c = 0; p->u.s.d = 0; p->u.s.e = id; p->u.s.g = (int)d;',q)) for k,s in O['00b030b0'] if 'p->a = 19; p->b = z;' in s for i,q in enumerate(('p->a = 19; p->u.s.e = id; p->u.s.g = (int)d; p->u.s.c = 0; p->u.s.d = 0; p->b = z;','p->u.s.e = id; p->u.s.g = (int)d; p->u.s.c = 0; p->u.s.d = 0; p->b = z; p->a = 19;','p->a = 19; p->u.s.c = 0; p->u.s.d = 0; p->b = z; p->u.s.e = id; p->u.s.g = (int)d;'))]
P=[]
for e in EN:
  for q in ('p->u.i.e = id; p->u.i.v = 0; p->a = 15; p->b = 16;','p->a = 15; p->b = 16; p->u.i.v = 0; p->u.i.e = id;'):
    for c in ('for (int i = 0; i < 4; i++) p->v.u[i] = v->u[i];','p->v.u[0] = v->u[0]; p->v.u[1] = v->u[1]; p->v.u[2] = v->u[2]; p->v.u[3] = v->u[3];'):
      P.append(X+'struct Pk : Hd { V v; };\nvoid f(H* h, int id, V* v) { Pk* p = (Pk*)fn_00c62684(h, 32); %s %s %s }'%(q,c,e%32))
C('00b02b08','P1HiP1V',*P)
P=[]
for o in it.permutations(('p->a = 25;','p->b = 16;','p->v.v = *(V4*)d;','p->u.s.e = id + 9;','p->u.s.c = 0;','p->u.s.d = 0;')):
 if o.index('p->v.v = *(V4*)d;')<o.index('p->u.s.c = 0;'):
  P.append(XU+'struct Pk : Hd { UV v; };\nvoid f(H* h, int id, V* s) { V* d = (V*)fn_00b32654(h->o, 16); *d = *s; Pk* p = (Pk*)fn_00c62684(h, 32); %s %s }'%(' '.join(o),EN[0]%32))
C('00b027c4','P1HiP1V',*P)
F['00b027c4']+=[(k+'q',s.replace('Pk* p = (Pk*)fn_00c62684(h, 32); ','Pk* p = (Pk*)fn_00c62684(h, 32); V4 q4 = *(V4*)d; ').replace('p->v.v = *(V4*)d;','p->v.v = q4;')) for k,s in F['00b027c4']]
F['00b03420']=[(k,s.replace('00b027c4','00b03420')) for k,s in F['00b027c4']]
if __name__=='__main__': main()
