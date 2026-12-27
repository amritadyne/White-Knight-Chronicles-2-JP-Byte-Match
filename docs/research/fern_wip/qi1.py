import re,itertools,sys
import qh1
from qh1 import *
w=sys.argv[1]; a={'w':'00ad29c0','r':'00ad824c'}[w]
F.clear()
h0=h[:h.index('Op* f(T* t')]
h0=h0.replace('struct T; struct At;','struct M { u64 z[5]; }; struct T { u8 z[288]; M m; }; struct At { u32 z[5]; u32 fl; };').replace('Nm nm; V v; u64 q[6]; Fh* a160; u32 z3[11]; u32 st;','Nm nm; V v; s64 a112, a120, a128, a136; void* a144; u32 z4[3]; Fh* a160; u32 z5; s64 a168, a176, a184; void* a192; u32 z6[3]; u32 st;').replace('u32 z[16]; u32 ty;','u32 z[7]; u32 fl; u32 z7[8]; u32 ty;')
h0=h0.replace('extern "C" { bool fn_00c5f30c(Fh*); ','extern "C" { bool fn_00c5f30c(Fh*); void fn_00adfe40(M*); void fn_00adfd88(M*); ')
h0+='''static inline const s64& mn(const s64& a, const s64& b) { if (@MN) return b; return a; }
static inline const s64& mx(const s64& a, const s64& b) { if (@MX) return b; return a; }
struct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } };
'''
A6='o->a192 = d; o->a144 = d; o->a128 = n; o->a168 = n; o->a112 = off; o->a184 = off;'
if w=='w':
  hh=h0+'''Op* f(T* t, At* at, Fh* h, void* d, s64 n, s64 off) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; @TW @A6 if (@OK) return @FA(@f1 0x80010706); if (@NE) return @FA(@f1 0x80010710); if (unlikely(n < 0)) return @FA(@f1 0x80010707); fn_00adfe40(&@9->m); if (@M1) { off = h->pos; @PP } @VI if (h->fl & 2) h->sz = mx(@8->sz, off + n); h->n++; fn_00adfd88(&@9->m); @L o->a184 = off; o->a112 = off; return fn_00ad2178(t, @f2); }'''
else:
  hh=h0+'''Op* f(T* t, At* at, Fh* h, void* d, s64 n, s64 off) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; @TW @A6 if (@OK) return @FA(@f1 0x80010706); if (unlikely(!(h->fl & 1))) return @FA(@f1 0x8001070e); if (unlikely(off < -1)) return @FA(@f1 0x8001070b); if (unlikely(n < 0)) return @FA(@f1 0x80010707); if (at && unlikely((at->fl & 0x3000) != 0)) return @FA(@f1 0x80010707); fn_00adfe40(&@9->m); if (@M1) { off = h->pos; @PP } @VN fn_00adfd88(&@9->m); if (h->fl & 0x300) o->fl |= 14; @L o->a184 = off; o->a112 = off; return fn_00ad2178(t, @f2); }'''
ty='11' if w=='w' else '10'
st=['@1->ty = %s;'%ty,'cp(&@2->nm, &@3->nm);','@4->st = 1;','@5->v.set(&v);','@6->a160 = @7;']
Ls=[' '.join(p) for p in itertools.permutations(st)]
b0=' '.join([st[0],st[2],st[1],st[3],st[4]]); Ls.remove(b0); Ls=[b0]+Ls
o1['L']=Ls
o1['NE']=['unlikely(h->v.eq(nv) || !(h->fl & 2))','h->v.eq(nv) || !(h->fl & 2)','h->v.eq(nv) || unlikely(!(h->fl & 2))','unlikely(h->v.eq(nv)) || !(h->fl & 2)']
o1['VI']=['V v; v.set(&h->v);','V v(h->v);','V v; v.set(&h2->v);']
o1['VN']=[x+y+z for q in o1['VI'] for x,y,z in ((q,' h->n++;',''),('h->n++; ',q,''))]
o1['MN']=['b < a','a > b']; o1['MX']=['a < b','b > a']
o1['M1']=['off == -1','unlikely(off == -1)']
o1['PP']=['h->pos = off + n;','h->pos += n;','h->pos = n + off;'] if w=='w' else [x%q for q in ('h2','h') for x in ('h->pos = mn(%s->sz, off + n);','h->pos = mn(%s->sz, n + off);','h->pos = mn(%s->sz, h->pos + n);')]
o1['A6']=[A6]; o1['8']=['h2','h']; o1['9']=['t','((T_tw*)t)']
o1['TW']=['Op_tw* o2 = (Op_tw*)o; Fh_tw* h2 = (Fh_tw*)h;']
hh=hh.replace('static inline Op* fail','struct T_tw : T {};\nstatic inline Op* fail',1)
def g(c):
    x=hh
    for k in ('L','VS','VI' if w=='w' else 'VN','NC','CP','TW','OK','NE','MN','MX','M1','PP','A6','1','2','3','4','5','6','7','8','9'): x=x.replace('@'+k,c[k])
    A,B,C=c['FF']; return x.replace('@FA',A).replace('@f1',B).replace('@f2',C)
if __name__=='__main__':
    open('build/try/qq.cpp','w').write('#include "wkc2.h"\n'+g({k:v[0] for k,v in o1.items()})+'\n// as ._Z1f %s\n'%a)
    desc(a,o1,g,90)
