import pl2,pk8,pm3
from pl2 import *
F.clear(); a='00acabd8'
h=pm3.H4[:pm3.H4.index('struct M {')]+'''extern "C" { int fn_00bc97a0(const char*, const char*); void* fn_00bc8580(void*, const void*, u32); }
struct Nm { const char* s; u32 h; }; struct V { u32 a, b, c; u64 d; u32 e; bool eq(const V& o) const { return @Q; } }; @NV
struct Op { u32 z[16]; int ty; int er; Nm nm; V v; s64 a112, a120, a128, a136; char* a144; u32 z3[3]; void* a160; s64 a168; s64 a176; s64 a184; char* a192; };
struct SG { u32 z[4]; void* (*cpy)(void*, const void*, u32); }; extern SG sg __asm__("lbl_0141c5d8");
static inline void mc(void* d, const void* s, s64 n) { @M }
static inline bool isr(const int* t) { return @T; }
static inline bool same(const Op* a, const Op* b) { @S }
static inline s64 mn(s64 a, s64 b) { @N }
int f(Op* a, Op* b) { if (a == b) return 0; @G @B }
'''
body='s64 x = b->a184; s64 y = a->a112; s64 e = x + b->a168; char* s = b->a192; char* d = a->a144; if (y >= x && y < e) { @1 a->a128 -= n; a->a112 += n; a->a176 += n; a->a144 = d + n; } else if (y + a->a128 > x && y + a->a128 < e) { @2 a->a128 -= n; a->a176 += n; } return a->a128 == 0;'
o1=dict(NV=['extern const V nv __asm__("lbl_0153d210");','extern V nv __asm__("lbl_0153d210");','V nv __asm__("lbl_0153d210");'],
 Q=['a == o.a && b == o.b && c == o.c && d == o.d && e == o.e'],
 M=['if (n > 4095) sg.cpy(d, s, (u32)n); else fn_00bc8580(d, s, (u32)n);','if ((u32)n >= 4096) sg.cpy(d, s, (u32)n); else fn_00bc8580(d, s, (u32)n);','if (likely((u32)n > 4095)) sg.cpy(d, s, (u32)n); else fn_00bc8580(d, s, (u32)n);','if (unlikely((u32)n <= 4095)) fn_00bc8580(d, s, (u32)n); else sg.cpy(d, s, (u32)n);'],
 T=['*t == 10 || *t == 6'],
 S=['if (!a->v.eq(nv) && b->v.eq(a->v)) return true; return a->nm.s && b->nm.s && fn_00bc97a0(a->nm.s, b->nm.s) == 0;','if (!nv.eq(a->v) && b->v.eq(a->v)) return true; return a->nm.s && b->nm.s && fn_00bc97a0(a->nm.s, b->nm.s) == 0;','return (!nv.eq(a->v) && a->v.eq(b->v)) || (a->nm.s && b->nm.s && fn_00bc97a0(a->nm.s, b->nm.s) == 0);','return (!nv.eq(a->v) && b->v.eq(a->v)) || (a->nm.s != 0 && b->nm.s != 0 && fn_00bc97a0(a->nm.s, b->nm.s) == 0);'],
 N=['return a < b ? a : b;','if (b < a) return b; return a;','if (a > b) a = b; return a;'],
 G=['if (!isr(&a->ty) || a->a128 == 0 || !isr(&b->ty) || !same(a, b)) return 0;','if (isr(&a->ty) && a->a128 != 0 && isr(&b->ty) && same(a, b)) ; else return 0;'],
 X1=['s64 o = y - x; s64 n = mn(b->a168 - o, a->a128); mc(d, s + o, n);','s64 n = b->a168 - (y - x); if (n > a->a128) n = a->a128; mc(d, s + (y - x), n);','s64 o = y - x; s64 n = b->a168 - o; s64 l = a->a128; if (n > l) n = l; mc(d, s + o, n);'],
 X2=['s64 o = x - y; s64 n = a->a128 - o; mc(d + o, s, n);'])
def g1(c):
    s=h.replace('@B',body).replace('@1',c['X1']).replace('@2',c['X2']).replace('@NV',c['NV'])
    for k in 'QMTSNG': s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__':
    s=g1({k:v[0] for k,v in o1.items()}); open('build/try/pr.cpp','w').write('#include "wkc2.h"\n'+s+'\n// as ._Z1fP2OpS0_ 00acabd8\n')
    desc(a,o1,g1,60)
