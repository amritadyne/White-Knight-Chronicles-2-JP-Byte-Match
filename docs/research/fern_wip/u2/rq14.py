import os
S=os.environ['S']
from rp1 import *
a='00b3fbc8'; b=open(S+'/u2/last_00b3fbc8.cpp').read()
b=b.replace('void fn_00bc8580(void*, const void*, u32);','DECL')
i=b.index('void* f(Ow* o'); base=b[:i]; V=[]
Rr='R* r = o->q->r; return (void*)((u32)p - r->b + r->x4);'
for d in ('void fn_00bc8580(void*, const void*, u32);','void fn_00bc8580(void*, const void*, u32) throw();','void* fn_00bc8580(void*, const void*, u32);'):
 for w,c in (('static inline void cp(void* d, const void* s, u32 n) { fn_00bc8580(d, s, n); }','cp(p, s, n);'),('static inline void cp(u32 d, const void* s, u32 n) { fn_00bc8580((void*)d, s, n); }','cp((u32)p, s, n);'),('static inline void cp(const void* s, void* d, u32 n) { fn_00bc8580(d, s, n); }','cp(s, p, n);'),('struct Wr { void* p; void cp(const void* s, u32 n) { fn_00bc8580(p, s, n); } };','Wr w; w.p = p; w.cp(s, n);'),('static inline void cp(volatile void* d, const volatile void* s, u32 n) { fn_00bc8580((void*)d, (void*)s, n); }','cp(p, s, n);'),('','void* d = (void*)(u32)p; fn_00bc8580(d, s, n);'),('','fn_00bc8580((char*)p, (char*)s, n);'),('','fn_00bc8580((void*)(u32)p, s, n);')):
  for ty in ('void*','volatile void*','u32'):
   for g in ('u32 m = n + 639 & ~127u; X p = (X)o->q->get(m);','X p = (X)o->q->get((n + 639) & ~127u);'):
    if ty!='void*' and 'cp(p' in c and 'volatile' not in w: continue
    if ty!='void*' and c in ('w.p = p;',): continue
    cc=c if ty=='void*' else c.replace('fn_00bc8580(p','fn_00bc8580((void*)p').replace('w.p = p','w.p = (void*)p').replace('cp(s, p','cp(s, (void*)p').replace('cp(p','cp((void*)p')
    V.append(base.replace('DECL',d)+w+'\nvoid* f(Ow* o, const void* s, u32 n) { %s %s %s }\n// as ._Z1fP2OwPKvj 00b3fbc8\n'%(g.replace('X',ty),cc,Rr))
go(a,V)
