import pn8
from pn8 import *
pn8.B8=pn8.B8[:pn8.B8.index('static inline M* mm()')].replace('static inline u32 cz(volatile u32* p, u32 n)','static inline u32 cy(volatile u32* a, volatile u32* b, u32 n) { u32 r; do { r = __lwarx(a); if (r != 0) break; } while (!__stwcx(b, n)); return r; }\nstatic inline u32 cz(volatile u32* p, u32 n)')+'@W'
fm='''static inline M* mm(G& g) { M* m; while ((m = (M*)ld((volatile u32*)&g.m)) == 0) { M* n = (M*)sg.al->v0(40, 0x10330103, 0, 0); @1 } return m; }
static inline C* cc(G& g, M* m) { C* c; while ((c = (C*)ld((volatile u32*)&g.c)) == 0) { C* n = (C*)sg.al->v0(24, 0x10340103, 0, 0); @2 } return c; }
'''
lo='M* m; while ((m = (M*)ld((volatile u32*)&h->m)) == 0) { M* n = (M*)sg.al->v0(40, 0x10330103, 0, 0); @1 } C* c; while ((c = (C*)ld((volatile u32*)&h->c)) == 0) { C* n = (C*)sg.al->v0(24, 0x10340103, 0, 0); @2 }'.replace('@1','@3').replace('@2','@4')
o8['W']=[fm+'void f(M** pm, C** pc) { G& h = g; M* m = mm(h); C* c = cc(h, m); @I }','void f(M** pm, C** pc) { G* h = &g; '+lo+' @I }',fm+'static inline void gt(G* h, M** pm, C** pc) { M* m = mm(*h); C* c = cc(*h, m); @I }\nvoid f(M** pm, C** pc) { gt(&g, pm, pc); }','static inline void gt(G* h, M** pm, C** pc) { '+lo+' @I }\nvoid f(M** pm, C** pc) { gt(&g, pm, pc); }']
o8['Z']+=['return cy(p, p, n);','volatile u32* a = p; volatile u32* b = p; return cy(a, b, n);','u32 r; do { r = __lwarx((volatile void*)p); if (r != 0) break; } while (!__stwcx((volatile void*)p, n)); return r;','u32 r; volatile u32* q = p; while (1) { r = __lwarx(q); if (r) break; if (__stwcx(p, n)) break; } return r;']
o8['K']+=['bool o = n != 0; if (unlikely(o == false)) continue; @X','int o = n != 0; if (unlikely(!o)) continue; @X','bool o = !!n; if (unlikely(!o)) continue; @X']
o8['B']+=['if (n) { fn_00adf308(n, n1); } else continue;','if (!n) continue; else fn_00adf308(n, n1);','if (unlikely(n == 0)) continue; fn_00adf308(n, n1);']
o8['X']+=['if (cz((volatile u32*)&g.F, (u32)n) != 0) { if (o) { DT(n); sg.al->v1(n, TG, 0, 0); } }','bool w = cz((volatile u32*)&g.F, (u32)n) == 0; if (likely(w)) continue; if (o) { DT(n); sg.al->v1(n, TG, 0, 0); }']
def g10(c):
    s=pn8.B8.replace('@W',c['W']).replace('@I',c['I']).replace('@Z',c['Z'])
    b=(c['B']+' '+c['K']).replace('@X',c['X'])
    b1=b.replace('.F','.m').replace('DT',c['D']).replace('TG','0x10330103')
    b2=b.replace('.F','.c').replace('DT','fn_00adf080').replace('TG','0x10340103').replace('fn_00adf308(n, n1)','fn_00adf134(n, n1, n2, m)')
    return s.replace('@1',b1).replace('@2',b2).replace('@3',b1.replace('g.','h->').replace('sh->al','sg.al')).replace('@4',b2.replace('g.','h->').replace('sh->al','sg.al'))
if __name__=='__main__': desc(a6,o8,g10,90)
