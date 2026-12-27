import pl2,pk8,pm3
from pl2 import *
F.clear(); a='00ae2938'
h=pm3.H4[:pm3.H4.index('struct M {')]+'''struct M { u64 z[5]; }; struct T { u8 z[288]; M m; };
struct Fh { u32 z[2]; T* t; u32 z1[13]; s64 pos; s64 sz; u32 fl; int n; };
extern "C" { bool fn_00c5f30c(Fh*); bool fn_00c5f334(T*); void fn_00adfe40(M*); void fn_00adfd88(M*); }
static inline void so(s64* o, s64 v) { if (o) *o = v; }
int f(Fh* h, s64 off, @W w, s64* out) { @C fn_00adfe40(&h->t->m); @S @P @O fn_00adfd88(&h->t->m); return r; }
'''
sw=lambda d,o:'%s switch (w) { %s }'%(d,' '.join(o))
c_={'0':'case 0: p = off; break;','0r':'case 0: r = 0; p = off; break;','1':'case 1: p = off + h->pos; break;','2':'case 2: p = off + h->sz; break;','d':'default: r = 0x80010707; break;','dp':'default: r = 0x80010707; p = off; break;'}
Ss=[]
for d in ('int r = 0; s64 p = off;','s64 p = off; int r = 0;'):
    for o in (('0','1','2','d'),('1','2','d'),('0','1','2','dp'),('d','1','2'),('2','1','d'),('1','2','0','d')): Ss.append(sw(d,[c_[x] for x in o]))
o1=dict(W=['u8','int','u32'],C=['if (unlikely(!fn_00c5f30c(h)) || unlikely(!fn_00c5f334(h->t))) return 0x80010706;'],S=Ss,
 P=['if (unlikely(p < 0) || unlikely(h->sz < p)) r = 0x8001070b; else h->pos = p;','if (unlikely(p < 0) || unlikely(p > h->sz)) r = 0x8001070b; else h->pos = p;','if (p < 0 || p > h->sz) r = 0x8001070b; else h->pos = p;'],
 O=['if (out) *out = h->pos;','so(out, h->pos);','s64* q = out; if (q) *out = h->pos;'])
o1['M']=['','M* m = &h->t->m; ']
def g1(c):
    s=h
    for k in 'WCSPO': s=s.replace('@'+k,c[k])
    if c['M']: s=s.replace('fn_00adfe40(&h->t->m)','M* m = &h->t->m; fn_00adfe40(m)').replace('fn_00adfd88(&h->t->m); return','fn_00adfd88(m); return')
    return s
if __name__=='__main__': desc(a,o1,g1,60)
