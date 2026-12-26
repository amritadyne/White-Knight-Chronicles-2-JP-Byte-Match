import pl2,pk8
from pl2 import *
import pclimb
a2='00ad824c'
c0={k:v[0] for k,v in opt.items()}
T2=pk8.T_
k=T2.index('Op* f(T* t'); hd=T2[:k]
hd=hd.replace('static inline const s64& mx','static inline const s64& mn(const s64& a, const s64& b) { if (@C) return b; return a; }\nstatic inline const s64& mx').replace('if (@C) return b; return a; }\nstatic inline const s64& mx','@M }\nstatic inline const s64& mx')
B2=hd+'Op* f(T* t, At* at, Fh* h, void* d, s64 n, s64 off) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; @A if (unlikely(!fn_00c5f30c(h)) || unlikely(h->t != t)) return fail(t, o, 0x80010706); if (unlikely((h->fl & 1) == 0)) return fail(t, o, 0x8001070e); if (unlikely(off < -1)) return fail(t, o, 0x8001070b); if (unlikely(n < 0)) return fail(t, o, 0x80010707); if (at && @X) return fail(t, o, 0x80010707); fn_00adfe40(&t->m); if (off == -1) { off = h->pos; h->pos = mn(h->sz, off + n); } @G h->n++; fn_00adfd88(&t->m); if (h->fl & 0x300) o->fl |= 14; @L return fn_00ad2178(t, o); }'
o2=dict(opt); o2['A']=['o->a144 = d; o->a192 = d; o->a128 = n; o->a168 = n; o->a112 = off; o->a184 = off;','o->a192 = d; o->a144 = d; o->a128 = n; o->a168 = n; o->a112 = off; o->a184 = off;']
o2['X']=['unlikely((at->fl & 0x3000) != 0)']; o2['M']=['if (b < a) return b; return a;','if (a > b) return b; return a;']
o2['D']=opt['D'][:3]; o2['L']=opt['L'][:20]
def gen2(c):
    s=B2
    for k in ('L','Z','V','W','D','G','N','A','X','M','C'): s=s.replace('@'+k,c[k])
    return s
F.clear()
a3='00ad2c94'
hh=H.replace('const void* a144; u32 z3[3];','u32 a144; u16 a148; u16 z148; u32 z3[2];').replace('const void* a192;','void* a192;')+X(a3,'void* fn_00ad1df4(T*, u32, const char*)')
f_='fail(t, o, 0x80010707)'
o3=dict(N=['o->ty = 9; o->a168 = 4; sn(&o->nm, path);'],
 I=['if (unlikely(m == 0)) return %s;'%f_],
 J=['if (at && unlikely((at->fl & ~0x880) != 0)) return %s;'%f_,'if (unlikely(at && (at->fl & ~0x880) != 0)) return %s;'%f_],
 K=['if ((m & 0x1c) && unlikely(!(m & 2))) return %s;'%f_,'if ((m & 0x1c) && unlikely(((m >> 1) & 1) == 0)) return %s;'%f_,'if ((m & 0x1c) != 0) { bool w = (m & 2) != 0; if (unlikely(!w)) return %s; }'%f_],
 S=['if (unlikely((m & 0x300) != 0)) { if ((m & ~0x381) != 0) return F; if (fn_00acf180(m & 0x300) > 1) return F; if ((m & 0x100) && (at == 0 || at->cb == 0)) return F; }'.replace('F',f_),'u32 k = m & 0x300; if (unlikely(k != 0)) { if ((m & ~0x381) != 0) return F; if (fn_00acf180(k) > 1) return F; if ((m & 0x100) && (at == 0 || at->cb == 0)) return F; }'.replace('F',f_)],
 H=['void* h = fn_00ad1df4(t, m, path); *out = h; if (unlikely(h == 0)) return fail(t, o, 0x8001070a);','void* h = *out = fn_00ad1df4(t, m, path); if (unlikely(h == 0)) return fail(t, o, 0x8001070a);'],
 P=[P0],
 L=perms(['o->a168 = 4;','o->a192 = out;','o->ty = 9;','o->a148 = m;','o->st = 7;','o->a160 = h;'],24),
 Q=['sn(&o->nm, path);'],R=['if (out) *out = 0;','if (likely(out != 0)) *out = 0;'],W=['if (unlikely(out == 0)) return %s;'%f_])
B3=hh+'Op* f(T* t, At* at, const char* path, u32 m, void** out) { @R Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; @W @P @I @J @K @S @H @L @Q return fn_00ad2178(t, o); }'
B3=B3.replace('u32 z6, z7, cb;','u32 z6, z7, cb;')
def gen3(c):
    s=B3
    for k in 'NIJKSHPLQRW': s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__':
    desc(a3,o3,gen3,45); desc(a2,o2,gen2,40)
