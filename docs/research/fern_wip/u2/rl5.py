from rf1 import *
import itertools
H='''#include "wkc2.h"
struct Ob { u32 z[5]; u32 m_20; u32 y[11]; u32 m_68; u32 x[18]; u32 m_144; u32 w; u32 m_152; };
struct Rq { u32 z0[6]; int m_24; u32 m_28; };
struct Kk { u32 n, y[8]; };
struct Tf { u32 z[14]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); };
extern const Tf g_y;
extern "C" { int fn_00a59fdc(void*, u32*, Ob**, Ob**, int); void* fn_00bc80a0(void*, int, u32); }
'''
V=[]
for sg in ('Rq* p','volatile Rq* p_c','const Rq* p_c','void* p_c'):
 pre='' if '_c' not in sg else 'Rq* p = (Rq*)p_c; '
 for body in ('int r = fn_00a59fdc(a, &n.n, &d, &e, 0); if (r == 0) { if (e == 0) r = -11; else { if (p->m_24 == 0 && e->m_68 != 0) e->m_20 |= 0x80000000; goto out; } } p->m_24 = r; out: ',
  'int r = fn_00a59fdc(a, &n.n, &d, &e, 0); if (r == 0 && e == 0) r = -11; if (r != 0) p->m_24 = r; else if (p->m_24 == 0 && e->m_68 != 0) e->m_20 |= 0x80000000; ',
  'int r = fn_00a59fdc(a, &n.n, &d, &e, 0); if (r == 0 && !e) r = -11; if (r == 0) { if (p->m_24 == 0 && e->m_68 != 0) e->m_20 |= 0x80000000; } else p->m_24 = r; '):
  for dc in ('Kk n; Ob* d; Ob* e; ','Ob* e; Ob* d; Kk n; ','Ob* d; Ob* e; Kk n; '):
   for q in ('p, p, &p->m_24','p_c, p_c, &p->m_24','p_c, p_c, &((Rq*)p_c)->m_24'):
    if 'p_c' in q and '_c' not in sg: continue
    if 'volatile' in sg: q=q.replace('p_c, p_c','(Rq*)p_c, (Rq*)p_c')
    V.append(H+'int f(void* a, int b, int c, %s) { %s%s%sg_y.f(a, %s, 1, 0); return 52; }\n// as ._Z1fPviiP2Rq 00a6b6dc\n'%(sg,pre,dc,body,q))
try2('00a6b6dc',V,900)
