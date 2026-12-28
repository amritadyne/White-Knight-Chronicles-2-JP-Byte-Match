import os,itertools,swd,bat,re
from multiprocessing.pool import ThreadPool
S=os.environ['S']; T=bat.target('00bde430'); s=open(S+'/ty/00bde430_018.cpp').read(); J=[]
def ds(e): return s.replace('self->destroy()',e).replace('struct T16 ','typedef unsigned long long U8;\nstruct T16 ')
for dcl,e in (('U8 h = (U8)(u32)this;','((Pb*)(u32)h)->destroy()'),('U8 h = (u32)this;','((P*)(u32)h)->destroy()'),('u32 h = (u32)this;','((Pb*)h)->destroy()'),('u32 h = (u32)this;','((P*)h)->Pb::destroy()'),('u32 h = (u32)this;','dk((Pb*)h)'),('u32 h = (u32)this;','dk2(h)'),('U8 h = (u32)this;','dk3(h)'),('long long h = (long long)this;','dk3(h)'),('unsigned long h = (unsigned long)this;','((Pb*)h)->destroy()'),('unsigned long h = (unsigned long)this;','dkl(h)'),('G h(this);','h.kill()'),('Gu h(this);','((Pb*)h.p)->destroy()')):
  for loc in range(4):
    x=ds(e)
    x=x.replace('struct G {','static inline void dk(Pb* p) { p->destroy(); }\nstatic inline void dk2(u32 p) { ((Pb*)p)->destroy(); }\nstatic inline void dk3(U8 p) { ((Pb*)(u32)p)->destroy(); }\nstatic inline void dkl(unsigned long p) { ((Pb*)p)->destroy(); }\nstruct G {',1)
    if loc==0: x=x.replace('P* self = this;',dcl)
    if loc==1: x=x.replace('P* self = this;',dcl).replace('while (he() && Pb::init(c))','while (((P*)(u32)h)->he() && Pb::init(c))' if not dcl.startswith('G') else 'while (he() && ((Pb*)this)->init(c))')
    if loc==2: x=x.replace('P* self = this;',dcl).replace('while (he() && Pb::init(c))','while (he() && ((Pb*)(u32)h)->init(c))' if not dcl.startswith('G') else 'while (he() && Pb::initb(c))')
    if loc==3: x=x.replace('int in(const Cfg* c) { P* self = this;','int in(const Cfg* c) {').replace('while (he() && Pb::init(c)) {','while (he() && Pb::init(c)) { '+dcl)
    J.append((x,(dcl,e,loc)))
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bde430',k,x,['-O2']); return (bat.sc(T,q[1]) if q!='x' else 9999,n,k)
R=sorted(ThreadPool(4).map(g,list(enumerate(J)))); print(*R[:6],sep='\n'); print(swd.ERR[:1])
open(S+'/bde.cpp','w').write(J[R[0][2]][0])
print([(r[0],r[1]) for r in R if r[1][2]==1][:4])
x=s.replace('P* self = this;','u32 h = (u32)this; P* self = this;'); J=[]
for m in range(1,64):
    b=' || '.join((('((P*)h)->' if m>>i&1 else 'this->')+v) for i,v in enumerate(('a_','b_','c_','d_','e_','g_')))
    for q in (0,1):
        J.append((x.replace('while (he() &&','while (!(%s) &&'%b if q==0 else 'while (!(%s) &&'%b).replace('self->destroy()','self->destroy()' if q==0 else '((Pb*)h)->destroy()'),(m,q)))
R=sorted(ThreadPool(4).map(g,list(enumerate(J)))); print(R[:5])
open(S+'/bdf.cpp','w').write(J[R[0][2]][0])
print([(r[0],r[1]) for r in R][:70:3]); J=[]
base=s.replace('P* self = this;','u32 h = (u32)this; P* self = this;')
A=['((P*)h)->a_','this->a_','*(void**)(h + 24)','((void**)h)[6]','(void*)*(u32*)(h + 24)']
O=['h = (u32)this;','h = (u32)this + 24;','h = (u32)&a_;']
for a in A:
  for pre in ('','if (h == 0) return 0; ','if (!this) return 0; '):
    for cnd in ('while (!(%s || b_ || c_ || d_ || e_ || g_) &&','while (%s == 0 && b_ == 0 && c_ == 0 && d_ == 0 && e_ == 0 && g_ == 0 &&','if (%s) return 0; while (!(b_ || c_ || d_ || e_ || g_) &&','if (%s || b_ || c_ || d_ || e_ || g_) return 0; while (','while (!%s && !b_ && !c_ && !d_ && !e_ && !g_ &&'):
      for sd in ('self->destroy()','((P*)h)->destroy()','((Pb*)h)->destroy()'):
        for ii in ('Pb::init(c)','((Pb*)h)->init(c)'):
          J.append((base.replace('P* self = this;','P* self = this; '+pre).replace('while (he() &&',cnd%a).replace('Pb::init(c)',ii).replace('self->destroy()',sd),(a,pre,cnd[:22],sd,ii)))
R=sorted(ThreadPool(4).map(g,list(enumerate(J)))); print(R[:5])
open(S+'/bdf.cpp','w').write(J[R[0][2]][0])
