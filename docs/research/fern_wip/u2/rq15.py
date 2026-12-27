import os
S=os.environ['S']
from rp1 import *
a='00b3fbc8'; b=open(S+'/u2/last_00b3fde8.cpp').read(); V=[]
i=b.index('static inline void cm('); base=b[:i]
for cond in ('if (!(r->busy && r->sz >= n))','if (r->busy == 0 || r->sz < n)'):
 for w in ('r->w += n; if (r->e == r->w) r->w = r->b;','u32 w = r->w + n; r->w = w; if (r->e == w) r->w = r->b;'):
  for z in ('r->busy = 0; r->sz = 0;','r->sz = 0; r->busy = 0;','r->sz = r->busy = 0;'):
   for g in ('void* q = as(r, n, 50); cm(r, n); p = (u32)q; Z return q;','void* q = as(r, n, 50); cm(r, n); p = (u32)q; R* t = r; Z return q;','void* q = as(r, n, 50); cm(r, n, q, &p); return q;','void* q = as(r, n, 50); R* t = r; cm(t, n); p = (u32)q; Z return q;','void* q = as(r, n, 50); p = (u32)cm2(r, n, q); return q;'):
    for tl in ('R* r = o->q->r; return (void*)((u32)p - r->b + r->x4);','return (void*)((u32)p - o->q->r->b + o->q->r->x4);','return o->q->r->off(p);','R* r = o->q->r; u32 k = (u32)p - r->b; k += r->x4; return (void*)k;','return o->q->off(p);'):
     h=base.replace('u32 x24, rc, busy, sz; };','u32 x24, rc, busy, sz; void* off(void* p) const { return (void*)((u32)p - b + x4); } };')
     t=' __asm__ volatile ("tw 31,1,1"); '
     h+='static inline void cm(R* r, u32 n) { %s%s%s }\nstatic inline void cm(R* r, u32 n, void* q, u32* p) { %s%s%s *p = (u32)q; %s }\nstatic inline void* cm2(R* r, u32 n, void* q) { %s%s%s %s return q; }\n'%(cond,t,w,cond,t,w,z,cond,t,w,z)
     h+='struct Jq { R* r; u32 p; void* get(u32 n) { %s } void* off(void* p) const { return r->off(p); } };\nstruct Ow { u32 z[3]; Jq* q; };\n'%g.replace('Z',z.replace('r->','t->') if 'R* t' in g else z)
     V.append(h+'void* f(Ow* o, void* s, u32 n) { void* p = o->q->get((n + 639) & ~127u); fn_00bc8580(p, s, n); %s }\n// as ._Z1fP2OwPvj 00b3fbc8\n'%tl)
print(len(V)); go(a,V)
