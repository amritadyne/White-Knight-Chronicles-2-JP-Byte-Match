import re,itertools,sys
import qh1
from qh1 import *
a='00ad404c'; F.clear()
h0=h[:h.index('Op* f(T* t')]
h0=h0.replace('Nm nm; V v; u64 q[6]; Fh* a160; u32 z3[11]; u32 st;','Nm nm; V v; s64 a112, a120, a128, a136; void* a144; u32 z4[3]; Fh* a160; u32 z5; s64 a168, a176, a184; void* a192; u32 z6[3]; u32 st;').replace('u32 z[16]; u32 ty;','u32 z[7]; u32 fl; u32 z7[8]; u32 ty;')
h0=h0.replace('extern "C" { bool fn_00c5f30c(Fh*); ','extern "C" { bool fn_00c5f30c(Fh*); static __attribute__((noinline)) void fn_00ad3ea4(T* a0, Fh* a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } ')
hh=h0+'''Op* f(T* t, At* at, Fh* h) { Op* o = fn_00acf5e4(t, at); if (@Z) return 0; @TW if (@OK) return @FA(@f1 0x80010706); if (h->fl & 0x200) @8->fl |= 0x2000; @VI if (@NE) { fn_00ad3ea4(t, h); return fn_00ad20bc(t, @f2); } @L return fn_00ad2178(t, @f2); }'''
st=['@1->ty = 13;','cp(&@2->nm, &@3->nm);','@4->st = 8;','@5->v.set(&v);','@6->a160 = @7;','@6->a192 = @7;']
Ls=[' '.join(p) for p in itertools.permutations(st)]
b0=' '.join([st[i] for i in (0,2,1,3,4,5)]); Ls.remove(b0); o1['L']=[b0]+Ls
o1['NE']=['v.eq(nv)','unlikely(v.eq(nv))','nv.eq(v)']; o1['8']=['o','o2']
o1['VI']=['V v; v.set(&h->v);','V v; v.set(&h2->v);','V v = h->v;']
def g(c):
    x=hh
    for k in ('L','VS','NC','CP','Z','TW','OK','VI','NE','1','2','3','4','5','6','7','8'): x=x.replace('@'+k,c[k])
    A,B,C=c['FF']; return x.replace('@FA',A).replace('@f1',B).replace('@f2',C)


_g=g; n0=len(re.findall(r'struct V \{ *(@NC )?u32 a, b, c;',_g({k:v[0] for k,v in o1.items()}))); print('V',n0)
o1['VT']=['void* a; u32 b, c;','u32 a, b, c;','u32 a; void* b; u32 c;','u32 a, b; void* c;','void* a; void* b; u32 c;','int a; u32 b, c;','void *a, *b, *c;']
o1['VE']=['u32 e;','int e;','void* e;','bool e;']; o1['FT']=['int fl;','u32 fl;']; o1['ST']=['u32 st;','int st;']; o1['TY']=['u32 ty;','int ty;']
def g(c):
    x=_g(c); i=x.index('struct V {'); j=x.index('u32 e;',i)
    x=x[:i]+x[i:j].replace('u32 a, b, c;',c['VT'],1)+c['VE']+x[j+6:]
    k=x.index('struct Fh {'); x=x[:k]+x[k:].replace('u32 fl;',c['FT'],1)
    k=x.index('struct Op {'); return x[:k]+x[k:].replace('u32 st;',c['ST'],1).replace('u32 ty;',c['TY'],1)
if __name__=='__main__': desc(a,o1,g,100)
