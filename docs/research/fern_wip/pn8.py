import pn1
from pn1 import *
import subprocess
F.clear(); a6='00aca0c8'
i=pn1.h.index('struct M {'); H8=pn1.h[:i]
H8+='''struct M { u64 z[5]; }; struct C { u64 z[3]; };
struct Al { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); };
struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_0141c5d8");
struct G { M* volatile m; C* volatile c; }; extern G g __asm__("lbl_0153d238"); extern const char n1[] __asm__("lbl_01207b08"); extern const char n2[] __asm__("lbl_01207b10");
extern "C" { void fn_00adf308(M*, const char*); void fn_00adfefc(M*); void fn_00adf134(C*, const char*, const char*, M*); void fn_00adf080(C*); }
static inline u32 cz(volatile u32* p, u32 n) { @Z }
'''
o8=dict(
 Z=['u32 r; do { r = __lwarx(p); if (r != 0) break; } while (!__stwcx(p, n)); return r;','volatile u32* q = p; u32 r; do { r = __lwarx(q); if (r != 0) break; } while (!__stwcx(p, n)); return r;','return casr(p, 0, n);','do { u32 r = __lwarx(p); if (r != 0) return r; } while (!__stwcx(p, n)); return 0;','return casi(p, 0, n);'],
 B=['if (n) fn_00adf308(n, n1); else continue;','if (n == 0) continue; fn_00adf308(n, n1);','if (n) fn_00adf308(n, n1);'],
 K=['bool o = n != 0; if (unlikely(!o)) continue; @X','bool o = n != 0; if (likely(o)) { @X }','if (likely(n != 0)) { bool o = n != 0; @X }'],
 X=['if (likely(cz((volatile u32*)&g.F, (u32)n) == 0)) continue; if (o) { DT(n); sg.al->v1(n, TG, 0, 0); }','if (unlikely(cz((volatile u32*)&g.F, (u32)n) != 0)) { if (o) { DT(n); sg.al->v1(n, TG, 0, 0); } }','u32 r = cz((volatile u32*)&g.F, (u32)n); if (likely(r == 0)) continue; if (o) { DT(n); sg.al->v1(n, TG, 0, 0); }'],
 D=['fn_00adfefc'],
 W=['M* m; while ((m = (M*)ld((volatile u32*)&g.m)) == 0) { M* n = (M*)sg.al->v0(40, 0x10330103, 0, 0); @1 } C* c; while ((c = (C*)ld((volatile u32*)&g.c)) == 0) { C* n = (C*)sg.al->v0(24, 0x10340103, 0, 0); @2 }','M* m = mm(); C* c = cc(m);'],
 I=['if (pm) *pm = m; if (pc) *pc = c;'],
)
B8=H8+'static inline M* mm() { M* m; while ((m = (M*)ld((volatile u32*)&g.m)) == 0) { M* n = (M*)sg.al->v0(40, 0x10330103, 0, 0); @1 } return m; }\nstatic inline C* cc(M* m) { C* c; while ((c = (C*)ld((volatile u32*)&g.c)) == 0) { C* n = (C*)sg.al->v0(24, 0x10340103, 0, 0); @2 } return c; }\nvoid f(M** pm, C** pc) { @W @I }'
def g9(c):
    s=B8.replace('@W',c['W']).replace('@I',c['I']).replace('@Z',c['Z'])
    b=(c['B']+' '+c['K']).replace('@X',c['X'])
    s=s.replace('@1',b.replace('.F','.m').replace('DT',c['D']).replace('TG','0x10330103'))
    return s.replace('@2',b.replace('.F','.c').replace('DT','fn_00adf080').replace('TG','0x10340103').replace('fn_00adf308(n, n1)','fn_00adf134(n, n1, n2, m)'))
if __name__=='__main__': desc(a6,o8,g9,80)
