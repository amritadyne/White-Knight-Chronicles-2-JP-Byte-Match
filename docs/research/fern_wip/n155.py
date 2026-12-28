import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00b33ab4'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
o='u32 q = e->a; *b = e->c; v = q; e->c = 0;'; assert o in x
for n in itertools.product(('v = e->a; *b = e->c; e->c = 0;','u32 q = e->a; u8 z = e->c; v = q; *b = z; e->c = 0;','int q = e->a; *b = e->c; v = q; e->c = 0;','u32 h = e->a; v = h; *b = e->c; e->c = 0;','P* q = (P*)e->a; *b = e->c; v = (u32)q; e->c = 0;','E z = *e; v = z.a; *b = z.c; e->c = 0;','r = e->a; *b = e->c; v = r; e->c = 0;','P* q = e->p; *b = e->c; v = q; e->c = 0;'),(0,1,2)):
  y=x.replace(o,n[0]).replace('struct E {','struct P; struct E {')
  if 'e->p' in n[0]: y=y.replace('struct E { u32 a;','struct E { P* p;').replace('u32 v = 0;','P* v = 0;').replace('extern "C" u32 fn','extern "C" P* fn')
  if n[0][:2]=='r ': y=y.replace('u32 v = 0;','u32 r; u32 v = 0;')
  if n[1]==1: y=y.replace('*c = k; *a = t->y;','*a = t->y; *c = k;')
  if n[1]==2: y=y.replace('E* e = t->p + k;','E& e_ = t->p[k]; E* e = &e_;')
  J.append((y,n))
R=run(a,'fn_'+a,J,['-O3']); keep(a,'fn_'+a,'o3',R,J)
a='00e02e80'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
for i in range(41): J.append((dd(x,i),i))
for q in ('const Ro_X& operator=','void operator='): J.append((x.replace('Ro_%s& operator='%a,q.replace('X',a)).replace('return *this; } }; struct Tf','%s } }; struct Tf'%('return *this;' if 'const' in q else '')),q))
sy='_ZN11SP_%s1pERK11Tf_%s'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
