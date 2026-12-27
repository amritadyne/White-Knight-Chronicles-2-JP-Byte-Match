import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
h='''#include "wkc2.h"
struct Cf { u32 m_0, m_4, z8[2], m_16, z20, m_24, m_28, m_32, m_36, m_40, z44, m_48, m_52; }; struct Oz { u32 m_0, m_4, m_8, m_12, m_16, m_20; };
static inline u32 al(u32 v, u32 a) { return (v + a - 1) & ~(a - 1); }
static inline void am(u32& v, u32 a) { v = (v + a - 1) & ~(a - 1); }
struct Sz { u32 n, a; }; struct Bz { u32 v; Bz() : v(0) {} void ad(u32 s, u32 a) { v = al(v, a) + s; } };
'''
V=[]
M0=['u32 r = c->m_4 * al(c->m_0, 128) + al(c->m_4 * 12, 128) + 1023; r += c->m_52 * (c->m_48 * 256) + c->m_0 * c->m_48; o->m_0 = (r & ~127) + 30976;',
'u32 q = c->m_52 * (c->m_48 * 256) + c->m_0 * c->m_48; u32 r = c->m_4 * al(c->m_0, 128) + al(c->m_4 * 12, 128) + 896; o->m_0 = al(q + r, 128) + 30976;',
'u32 q = c->m_0 * c->m_48 + (c->m_48 * 256) * c->m_52; u32 r = al(c->m_4 * 12, 128) + c->m_4 * al(c->m_0, 128) + 896; o->m_0 = al(q + r, 128) + 30976;']
M8=['o->m_8 = al(c->m_40 * c->m_32 + c->m_16 * c->m_24, 1 << 20);','o->m_8 = al(c->m_16 * c->m_24 + c->m_32 * c->m_40, 1 << 20);']
MG=['o->m_16 = al(al(c->m_40 * c->m_36, 128) + c->m_28, 128);','o->m_16 = (al(c->m_36 * c->m_40, 128) + (c->m_28 + 127)) & ~127;']
for a in M0:
 for b in M8:
  for c in MG:
   for o in itertools.permutations((a,b,c,'o->m_4 = 128;','o->m_12 = 1 << 20;','o->m_20 = 128;')):
    if o.index('o->m_4 = 128;')>o.index('o->m_20 = 128;'): continue
    if hash(''.join(o))%3: continue
    V.append(h+'void f(const Cf* c, Oz* o) { '+' '.join(o)+' }\n// as ._Z1fPK2CfP2Oz 00b323c8\n')
print(len(V)); go('00b323c8',V[:1400])
