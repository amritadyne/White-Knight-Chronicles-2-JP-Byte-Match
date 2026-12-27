import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
h='''#include "wkc2.h"
struct Cx; typedef int (*Cb)(Cx*, u32); struct Cx { u32* m_0; u32* m_4; u32* m_8; Cb m_12; };
extern "C" RT fn_00ae37a0(Cx*, u32, int, u32, int, int, int);
static inline int rv(Cx* c, u32 n) { if (c->m_8 + n > c->m_4) { if (c->m_12(c, n) != 0) return -1; } return 0; }
'''
V=[]
SW=['u32 a, b; switch (m) { case 0: a = 0xfeed0000; b = 0xfeed0000; break; case 1: a = 0xfeed0001; b = 0xfeed0000; break; case 2: a = 0xfeed0000; b = 0xfeed0001; break; case 3: a = 0xfeed0001; b = 0xfeed0001; break; default: return 0x802100ff; } ',
'u32 a = 0xfeed0000, b = 0xfeed0000; switch (m) { case 0: break; case 1: a = 0xfeed0001; break; case 2: b = 0xfeed0001; break; case 3: b = 0xfeed0001; a = b; break; default: return 0x802100ff; } ',
'u32 a, b; switch (m) { case 0: a = b = 0xfeed0000; break; case 1: a = 0xfeed0001; b = 0xfeed0000; break; case 2: a = 0xfeed0000; b = 0xfeed0001; break; case 3: a = b = 0xfeed0001; break; default: return 0x802100ff; } ',
'u32 a = 0xfeed0000, b = 0xfeed0000; switch (m) { case 0: break; case 1: a = 0xfeed0001; break; case 2: b = 0xfeed0001; break; case 3: a = 0xfeed0001; b = 0xfeed0001; break; default: return 0x802100ff; } ']
RV=['if (c->m_8 + 3 > c->m_4) { if (c->m_12(c, 3) != 0) return 0x802100ff; } ','if (rv(c, 3)) return 0x802100ff; ','if (c->m_8 + 3 > c->m_4 && c->m_12(c, 3) != 0) return 0x802100ff; ','do { if (c->m_8 + 3 > c->m_4) if ((*c->m_12)(c, 3)) return 0x802100ff; } while (0); ']
W=['u32* p = c->m_8; p[0] = 0x82184; p[1] = a; p[2] = b; c->m_8 = p + 3; ','c->m_8[0] = 0x82184; c->m_8[1] = a; c->m_8[2] = b; c->m_8 += 3; ','u32* p = c->m_8; p[2] = b; p[1] = a; p[0] = 0x82184; c->m_8 += 3; ','u32* p = c->m_8; c->m_8 = p + 3; p[0] = 0x82184; p[1] = a; p[2] = b; ']
for rt in ('void','int'):
 for f in ('u32','int'):
  for mt in ('u32','int','u8'):
   for a in SW:
    for b in RV:
     for w in W:
      V.append(h.replace('RT',rt)+'%s f(Cx* c, %s m, u32 q, int r, u32 s, int t, int u, int v) { %s%s%sfn_00ae37a0(c, q, r, s, t, u, v); return 0; }\n// as ._Z1fP2Cx%sjijiii 00ae35f0\n'%(f,mt,a,b,w,{'u32':'j','int':'i','u8':'h'}[mt]))
go('00ae35f0',V)
h='''#include "wkc2.h"
struct Al { u32 z[4]; }; struct Hd { u32 m_0; u32 m_4; int m_8; u32 m_12; };
struct Rg { int m_0; u32 m_4, m_8, m_12, m_16, m_20, m_24; Hd* m_28; Al m_32; };
struct Tt { char z[108]; Rg* m_108; };
extern "C" { void fn_00b33864(Al*, u8); u32 fn_00b34268(Al*, u32*, u32*); void fn_0105ab88(char*); extern char* g_01550424; extern char lbl_01550424[]; }
'''
V=[]
CL=['if (r->m_28) { Hd* q = r->m_28; q->m_4 = (r->m_16 - r->m_24 - 16) >> 4; q->m_12 = 0; q->m_8 = r->m_0 != 3; q->m_0 = r->m_0; } ','Hd* q = r->m_28; if (q) { q->m_0 = r->m_0; q->m_4 = (r->m_16 - r->m_24 - 16) >> 4; q->m_8 = r->m_0 != 3; q->m_12 = 0; } ']
MD=['if (r->m_20 - r->m_16 < 128) { if (r->m_4) { if (r->m_28) r->m_28->m_12 = 1; fn_00b33864(&r->m_32, 0); } r->m_4 = fn_00b34268(&r->m_32, &r->m_12, &r->m_8); r->m_20 = r->m_12; r->m_28 = 0; r->m_16 = 0; r->m_24 = 0; } ']
EN=['r->m_24 = r->m_16; r->m_0 = 3; Hd* p = (Hd*)(r->m_4 + r->m_16); r->m_28 = p; p->m_0 = 3; p->m_4 = 0; p->m_8 = 0; r->m_16 += 16; if (p) p->m_12 = 1; ','r->m_0 = 3; r->m_24 = r->m_16; r->m_28 = (Hd*)(r->m_16 + r->m_4); r->m_28->m_0 = 3; r->m_28->m_4 = 0; r->m_28->m_8 = 0; r->m_16 += 16; if (r->m_28) r->m_28->m_12 = 1; ']
for a in CL:
 for b in MD:
  for c in EN:
   for e in ('fn_0105ab88(lbl_01550424 + 16);','fn_0105ab88(g_01550424 + 16);'):
    V.append(h+'void f(Tt* t) { Rg* r = t->m_108; '+a+b+c+'fn_00b33864(&r->m_32, 1); '+e+' }\n// as ._Z1fP2Tt 00b07e74\n')
go('00b07e74',V)
