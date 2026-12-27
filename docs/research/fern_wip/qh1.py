import re
from pk8 import desc
from pw1 import F,add,run,S,H0
F.clear(); a='00ad27d4'
def stu(r,n,ps):
    k=len(ps.split(',')); nm=['a%d'%i for i in range(k)]
    return 'static __attribute__((noinline)) %s %s(%s) { %s r; __asm__("" : "=r"(r) : %s); stub_any(); return r; }\n'%(r,n,', '.join(p.strip()+' '+q for p,q in zip(ps.split(','),nm)),r,', '.join('"r"(%s)'%q for q in nm))
h=H0+'''struct T; struct At; struct V { u32 a, b, c; u64 d; u32 e; void set(const V* p) { @VS } bool eq(const V& o) const { return a == o.a && b == o.b && c == o.c && d == o.d && e == o.e; } };
struct Nm { const char* s; u32 h; }; extern @NC V nv __asm__("lbl_0153d210");
struct Fh { u32 z[2]; T* t; u32 z1; V v; Nm nm; u64 z2; s64 pos; s64 sz; u32 fl; int n; };
struct Op { u32 z[16]; u32 ty; u32 er; Nm nm; V v; u64 q[6]; Fh* a160; u32 z3[11]; u32 st; };
extern "C" { bool fn_00c5f30c(Fh*); '''+stu('Op*','fn_00acf5e4','T*,At*')+stu('Op*','fn_00ad20bc','T*,Op*')+stu('Op*','fn_00ad2178','T*,Op*')+'''}
struct Op_tw : Op {}; struct Fh_tw : Fh {}; struct T_tw : T_tw0 {};
static inline Op* fail(T* t, Op* o, u32 e) { o->er = e; return fn_00ad20bc(t, o); }
static inline Op* fai2(T* t, Op* o, Op* p, u32 e) { p->er = e; return fn_00ad20bc(t, o); }
static inline void cp(Nm* d, const Nm* n) { @CP }
Op* f(T* t, At* at, Fh* h) { Op* o = fn_00acf5e4(t, at); if (@Z) return 0; @TW if (@OK) return @FA(@f1 0x80010706); @VI if (@NE) return @FA(@f1 0); @L return fn_00ad2178(t, @f2); }'''
h=h.replace(' struct T_tw : T_tw0 {};','')
st=['@1->ty = 12;','cp(&@2->nm, &@3->nm);','@4->st = 1;','@5->v.set(&v);','@6->a160 = @7;']
import itertools
Ls=[' '.join(p) for p in itertools.permutations(st)]
b0=' '.join([st[0],st[1],st[2],st[3],st[4]]); Ls.remove(b0); Ls=[b0]+Ls
o1=dict(VS=['a = p->a; b = p->b; c = p->c; d = p->d; e = p->e;','e = p->e; a = p->a; b = p->b; c = p->c; d = p->d;'],NC=['','const'],
 CP=['u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h;','u32 s = (u32)n->s; if (*(const u8*)s == 0) s = 0; d->s = (const char*)s; d->h = n->h;','const char* s = n->s; const char* r = 0; if (*s) r = n->s; d->s = r; d->h = n->h;'],
 Z=['unlikely(o == 0)'],TW=['Op_tw* o2 = (Op_tw*)o; Fh_tw* h2 = (Fh_tw*)h;'],
 OK=['unlikely(!fn_00c5f30c(h)) || unlikely(h->t != t)','!(likely(fn_00c5f30c(h)) && likely(h->t == t))'],
 VI=['V v; v.set(&h->v);','V v = h->v;','V v; v = h->v;'],
 NE=['nv.eq(v) || !(h->fl & 2)','v.eq(nv) || !(h->fl & 2)','nv.eq(v) || unlikely(!(h->fl & 2))'],L=Ls)
for k in ('1','4','6'): o1[k]=['o','o2']
for k in ('2','5'): o1[k]=['o2','o']
o1['3']=['h2','h']; o1['7']=['h2','h']; o1['FF']=[('fail','t, o,','o'),('fai2','t, o2, o,','o2'),('fai2','t, o, o2,','o'),('fail','t, o2,','o2'),('fail','t, o,','o2')]
def g(c):
    x=h
    for k in ('L','VS','NC','CP','Z','TW','OK','VI','NE','1','2','3','4','5','6','7'): x=x.replace('@'+k,c[k])
    A,B,C=c['FF']; return x.replace('@FA',A).replace('@f1',B).replace('@f2',C)
if __name__=='__main__':
    open('build/try/qq.cpp','w').write('#include "wkc2.h"\n'+g({k:v[0] for k,v in o1.items()})+'\n// as ._Z1f 00ad27d4\n')
    desc(a,o1,g,80)
