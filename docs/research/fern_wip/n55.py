import os,itertools,swd,bat,re
from multiprocessing.pool import ThreadPool
S=os.environ['S']; T=bat.target('00bde430'); s=open(S+'/ty/00bde430_018.cpp').read(); J=[]
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bde430',k,x,['-O2']); 
    if q=='x': return (9999,n,k)
    I=q[1]; return (bat.sc(T,I),n,k,[i for i,y in enumerate(I) if y.startswith('clrldi') and y.endswith('r3,32')][:2])
for ty in ('unsigned long long','long long','unsigned long','long'):
  for c in ('(u32)this','(%s)(u32)this'%ty,'(%s)this'%ty):
    for e in ('((void (*)(%s))(*(void***)this)[3])(h)'%ty,'((void (*)(%s))((void**)*(void**)self)[3])(h)'%ty,'((Pb*)h)->destroy()','((void (**)(%s))*(u32*)self)[3](h)'%ty):
      J.append((s.replace('P* self = this;','P* self = this; %s h = %s;'%(ty,c)).replace('self->destroy()',e),(ty,c,e)))
# he() through a separate object
for e in ('self','((Pb*)h)','h2'):
  for w in ('const P* z = (const P*)h; while (z->he() &&','while (hh(h) &&','while (hh((u32)this) &&','while (hp((P*)h) &&','while (he() && h &&','while (h && he() &&','while (hv(this) &&'):
    J.append((s.replace('P* self = this;','P* self = this; u32 h = (u32)this; Pb* h2 = (Pb*)h;').replace('while (he() &&',w).replace('self->',e+'->').replace('extern "C" int fn_00bde430','').replace('struct P : Pb {','struct P; static inline bool hh(u32 h); static inline bool hp(const P* h); static inline bool hv(const volatile P* h);\nstruct P : Pb {').replace('(P* p, const Cfg* c) { return p->in(c); }','static inline bool hh(u32 h) { const P* p = (const P*)h; return !(p->a_ || p->b_ || p->c_ || p->d_ || p->e_ || p->g_); }\nstatic inline bool hp(const P* p) { return !(p->a_ || p->b_ || p->c_ || p->d_ || p->e_ || p->g_); }\nstatic inline bool hv(const volatile P* p) { return !(p->a_ || p->b_ || p->c_ || p->d_ || p->e_ || p->g_); }\nextern "C" int fn_00bde430(P* p, const Cfg* c) { return p->in(c); }'),(e,w)))
R=sorted(ThreadPool(4).map(g,list(enumerate(J)))); print(*R[:9],sep='\n'); print(swd.ERR[:1]); print([r for r in R if len(r)>3 and r[3] and r[3][0]<12][:5])
