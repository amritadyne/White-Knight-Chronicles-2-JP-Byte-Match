import os,itertools,swd,bat,re
from multiprocessing.pool import ThreadPool
S=os.environ['S']; T=bat.target('00bde764')
s=open(S+'/gm/u2_00bde430.cpp').read(); H=s[:s.index('struct P : Pb')]
CF={'v':'struct Cf { union { __vector float v; u32 w[4]; } p, q; %s };','r':'struct __attribute__((aligned(16))) Cf { u32 w[8]; %s };','vv':'struct V4 { union { __vector float v; u32 w[4]; }; V4() {} V4(const V4& o) : v(o.v) {} }; struct Cf { V4 p, q; %s };','un':'struct Cf { union { struct { __vector float v0, v1; }; u32 w[8]; }; %s };'}
def w(k,i): return 'w[%d]'%i if k in('r','un') else ('p' if i<4 else 'q')+'.w[%d]'%(i%4)
J=[]
for k in CF:
  for zi in range(5):
    seqs={0:[7]+list(range(7)),1:list(range(8)),2:list(range(7))+[7]}
    if zi<3: cons='Cf() { '+' '.join(w(k,i)+' = 0;' for i in seqs[zi])+' }'
    elif zi==3: cons='Cf() { for (int i = 0; i < 7; i++) ((u32*)this)[i] = 0; ((u32*)this)[7] = 0; }'
    else: cons='Cf() { ((u32*)this)[7] = 0; for (int i = 0; i < 7; i++) ((u32*)this)[i] = 0; }'
    for cp in (0,1):
      for h in ('long long h = (u32)p;','u32 h = (u32)p;'):
       for gd in (0,1):
        c=cons+(' Cf(const Cf& o) { *(__vector float*)this = *(const __vector float*)&o; ((__vector float*)this)[1] = ((const __vector float*)&o)[1]; }' if cp else '')
        x=H+CF[k]%c+'\nextern "C" { void* fn_0002baf8(u32, K); void fn_00bc4260(void*, Cf*, void*); void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a40(void*); void fn_00bc3c90(void*, void*); }\nstruct Ob { char z[208]; Ob(Cf, void*) __asm__("fn_00bc4260"); static void* operator new(__SIZE_TYPE__ n, int t) throw() { return fn_0002baf8(n, K(t)); } static void operator delete(void*, int) { } };\n'
        x+='struct P : Pb { Ob* a_; void *b_, *c_; bool he() const { return !(b_ || c_); } };\n#define KILL ((void (*)(long long))((void**)*(void**)p)[3])(h)\nextern "C" int fn_00bde764(P* q, const Cfg* c) {\n  P* p = q; %s\n  if (p->Pb::init(c) && p->he()) {\n'%h
        A='    p->a_ = new (10) Ob(Cf(), c->w); if (!p->a_) { KILL; return 0; }\n' if gd==0 else '    Cf z; p->a_ = new (10) Ob(z, c->w); if (!p->a_) { KILL; return 0; }\n'
        x+=A+'    p->b_ = fn_0002b9a0(K(c->tag), c->n * 48 & ~15, 0); if (!p->b_) { KILL; return 0; }\n    p->c_ = fn_0002b9a0(K(c->tag), c->n * 48 & ~15, 0); if (!p->c_) { KILL; return 0; }\n    fn_00bc3a20(fn_00096b70()); fn_00bc3c90(fn_00096b70(), p->a_); fn_00bc3a40(fn_00096b70());\n    return 1;\n  }\n  return 0;\n}\n'
        J.append((x,(k,zi,cp,h[:4],gd)))
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bde764',k,x,['-O2','-fno-exceptions'])
    return (bat.sc(T,q[1]) if q!='x' else 9999,n,k)
if __name__=='__main__':
    R=sorted(ThreadPool(4).map(g,list(enumerate(J)))); print(*R[:6],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
    open(S+'/bdi.cpp','w').write(J[R[0][2]][0])
