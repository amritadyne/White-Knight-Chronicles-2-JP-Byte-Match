import mx1; from mx1 import *
F.clear()
from mam import main
AP=['u32 c = cur; char* p = base + c; last = c; Q','last = cur; char* p = base + cur; Q','last = cur; char* p = base + last; Q','char* p = base + cur; last = cur; Q']
BD=D9.replace('VV','').replace('WW','').replace('CT',CT[1]).replace('AL',AL[3])
PK=['p->a = 0; p->t = T; p->n = N; X','p->t = T; p->n = N; p->a = 0; X','p->n = N; p->t = T; p->a = 0; X','p->t = T; p->a = 0; p->n = N; X']
for a,t,nn,s,x,sig in (('00b0516c',26,0,16,'','P1C'),('00b069a8',27,0,16,'','P1C'),('00b05714',34,16,32,'p->d = v;','P1Cj')):
  L=[]
  for ap in AP+[AL[3].replace('cur += n;','').replace('set = true;','').replace('return base + last;','char* p = base + last; Q')]:
   for pk in PK:
    for e in ('c->b->set = false; c->b->cur = c->b->last + %d;'%s,'c->b->cur = c->b->last + %d; c->b->set = false;'%s):
     L.append(SA+BD.replace('inline void* get(','inline void* app() { %s } inline void* get('%ap.replace('Q','return p;'))+'void f(C* c%s) { if (!c->b->fit(%d)) c->grow(); Pk* p = (Pk*)c->b->app(); %s %s }'%(', u32 v' if x else '',s,pk.replace('T;','%d;'%t).replace('N;','%d;'%nn).replace('X',x),e))
     L.append(SA+BD+'void f(C* c%s) { if (!c->b->fit(%d)) c->grow(); Pk* p = (Pk*)c->b->get(%d); %s %s }'%(', u32 v' if x else '',s,s,pk.replace('T;','%d;'%t).replace('N;','%d;'%nn).replace('X',x),e)) if ap==AP[0] else 0
  C(a,sig,*L)
if __name__=='__main__': main()
