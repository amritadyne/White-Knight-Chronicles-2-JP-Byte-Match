from rf1 import *
H='''#include "wkc2.h"
struct Ob { u32 z[36]; int m_144; u32 w; int m_152; };
struct Rq { u32 z0[6]; int m_24; u32 m_28; };
struct Tf { u32 z[14]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); };
struct Kk { u32 n, y[8]; }; struct Bf { u32 m_0; Kk k; u32 m_40, m_44, m_48, m_52, x[7]; };
extern const Tf g_y;
extern "C" { int fn_00a59fdc(void*, u32*, Ob**, Ob**, int); void* fn_00bc80a0(void*, int, u32); }
'''
V=[]
A='fn_00a59fdc(a, &s.k.n, &d, &e, 1)'
for pt in ('Rq* p','u32 p','const Rq* p'):
 for ap in ('void* a','u32 a'):
  aa=lambda x:x if 'void' in ap else x.replace('(a,','((void*)a,')
  pp='p' if '*' in pt else '(void*)p'
  for w in ('int','u32'):
   for t in ('G; if (B != 0) return -1; s.m_40 = e->m_144; if (e->m_152) { s.m_52 = e->m_152; C; } return 16;',
    'G; W r = B; if (r != 0) r = -1; else { s.m_40 = e->m_144; r = 16; if (e->m_152) { s.m_52 = e->m_152; C; r = 16; } } return r;',
    'W r = -1; G; if (B == 0) { s.m_40 = e->m_144; if (e->m_152) { s.m_52 = e->m_152; C; } r = 16; } return r;',
    'W r; G; if (B != 0) r = -1; else { r = 16; s.m_40 = e->m_144; if (e->m_152) { s.m_52 = e->m_152; C; } } return r;',
    'G; if (B != 0) return -1; s.m_40 = e->m_144; u32 q = e->m_152; if (q) { s.m_52 = q; C; } return 16;',
    'G; W r = -1; if (B == 0) { s.m_40 = e->m_144; r = 16; s.m_52 = e->m_152; if (s.m_52) C; } return r;',
    'G; if (B != 0) goto er; s.m_40 = e->m_144; if (e->m_152 != 0) { s.m_52 = e->m_152; C; } return 16; er: return -1;'):
    b=t.replace('G;','Bf s; Ob* d; Ob* e; fn_00bc80a0(&s, 0, 84);').replace('B ',aa(A)+' ').replace('B;',aa(A)+';').replace('C;',aa('g_y.f(a, %s, 0, 0, 1, &s);'%pp)).replace('W ',w+' ')
    V.append(H+'int f(%s, int b, int c, %s) { %s }\n// as ._Z1fPviiP2Rq 00a6b7bc\n'%(ap,pt,b))
try2('00a6b7bc',V,900)
import bat
V=[]
G='Bf s; Ob* d; Ob* e; fn_00bc80a0(&s, 0, 84); '
C='g_y.f(a, p, 0, 0, 1, &s);'
import itertools
for w in ('int','long','u32'):
 for t in ('W r; if (B != 0) r = -1; else { int x = e->m_152; s.m_40 = e->m_144; r = 16; if (x != 0) { s.m_52 = x; C r = 16; } } return r;',
  'if (B != 0) return -1; int x = e->m_152; s.m_40 = e->m_144; if (x == 0) return 16; s.m_52 = x; C return 16;',
  'if (B != 0) return -1; int x = e->m_152; s.m_40 = e->m_144; if (x != 0) { s.m_52 = x; C } return 16;',
  'W r = -1; if (B == 0) { int x = e->m_152; r = 16; s.m_40 = e->m_144; if (x != 0) { s.m_52 = x; C } } return r;',
  'W r = -1; if (B == 0) { int x = e->m_152; s.m_40 = e->m_144; r = 16; if (x != 0) { s.m_52 = x; C r = 16; } } return r;',
  'W r = -1; if (B == 0) { r = 16; s.m_40 = e->m_144; if (e->m_152 != 0) { s.m_52 = e->m_152; C r = 16; } } return r;',
  'W r = -1; do { if (B != 0) break; s.m_40 = e->m_144; r = 16; if (e->m_152 == 0) break; s.m_52 = e->m_152; C r = 16; } while (0); return r;',
  'W r = -1; if (B != 0) goto o; s.m_40 = e->m_144; r = sizeof(Q4); if (e->m_152 == 0) goto o; s.m_52 = e->m_152; C r = 16; o: return r;'):
  for sg in ('int f(','long f(','short f('):
   V.append(H+'struct Q4 { u32 a[4]; };\n'+sg+'void* a, int b, int c, Rq* p) { '+G+t.replace('B ','fn_00a59fdc(a, &s.k.n, &d, &e, 1) ').replace('C ',C+' ').replace('W ',w+' ')+' }\n// as ._Z1fPviiP2Rq 00a6b7bc\n')
r,D=bat.score('00a6b7bc',V,fl=['-O2']); print(r); 
try2('00a6b7bc',V,900)
