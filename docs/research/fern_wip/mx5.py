import mx4; from mx4 import *
F.clear()
from mam import main
BD3=BD.replace('struct Pk { u16 t, n; u32 a; u32 b, c; u32 d; };','struct Pk { u16 t, n; union { u32 a; int e; short s[2]; }; u32 b, c; u32 d; };')
BD4=BD.replace('struct Pk { u16 t, n; u32 a; u32 b, c; u32 d; };','struct Pk { u16 t, n; union { struct { u32 a; u32 b, c; }; struct { short s[4]; } z; }; u32 d; };')
for a,t,nn,s,x,sig in (('00b0516c',26,0,16,'','P1C'),('00b069a8',27,0,16,'','P1C'),('00b05714',34,16,32,'p->d = v;','P1Cj')):
  L=[]
  for ap in ['q->last = q->cur; Pk* p = (Pk*)(q->base + q->last);','q->last = q->cur; char* z = q->base; z += q->last; Pk* p = (Pk*)z;','u32 z = q->cur; Pk* p = (Pk*)(q->base + z); q->last = z;']:
   for pk in PK+['p->a = 0; X p->t = T; p->n = N;','p->t = T; X p->a = 0; p->n = N;']:
    for e in ('q->set = false; q->cur = q->last + %d;'%s,'q->cur = q->last + %d; q->set = false;'%s):
     for B in (BD3,BD4):
      L.append(SA+B+'void f(C* c%s) { if (!c->b->fit(%d)) c->grow(); Bf* q = c->b; %s %s %s }'%(', u32 v' if x else '',s,ap,pk.replace('T;','%d;'%t).replace('N;','%d;'%nn).replace('X',x),e))
  C(a,sig,*L)
if __name__=='__main__': main()
