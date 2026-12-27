import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
# 00b42020 viewport/scissor write
h='''#include "wkc2.h"
struct Cu { u32 z[2]; u32* m_8; }; struct Hd { u32 z[2]; char* m_8; };
struct Rc { u32 x, y, w, h; }; struct Ar { u32 z[4]; Rc r; }; struct R4 { u16 x, y, w, h; };
struct Sb { char z[2676]; u8 m_2676; char y[11]; R4 m_2688; }; struct Dv { char z[68]; R4 m_68; char y[644]; Sb s; };
static inline void c3(Cu* c, u32 a, u32 b, u32 d) { u32* p = c->m_8; p[0] = a; p[1] = b; p[2] = d; c->m_8 = p + 3; }
static inline void c4(Cu* c, u32 a, u32 b, u32 d) { u32* p = c->m_8; c->m_8 = p + 3; p[0] = a; p[1] = b; p[2] = d; }
static inline void vs(Cu* c, u16 x, u16 y, u16 w, u16 h) { u32* p = c->m_8; p[0] = 0x808c0; p[1] = x | (w << 16); p[2] = y | (h << 16); c->m_8 = p + 3; }
static inline void vt(Cu* c, u16 x, u16 y, u16 w, u16 h) { u32* p = c->m_8; p[0] = 0x808c0; p[1] = (w << 16) | x; p[2] = (h << 16) | y; c->m_8 += 3; }
'''
V=[]
GT=['u32 x = a->r.x, y = a->r.y, w = a->r.w, h = a->r.h; ','const Rc& r = a->r; u32 x = r.x, y = r.y, w = r.w, h = r.h; ','const Rc* r = &a->r; u32 x = r->x; u32 y = r->y; u32 w = r->w; u32 h = r->h; ']
S1=['d->s.m_2688.x = x; d->s.m_2688.y = y; d->s.m_2688.w = w; d->s.m_2688.h = h; ','Sb* s = &d->s; s->m_2688.x = x; s->m_2688.y = y; s->m_2688.w = w; s->m_2688.h = h; ']
S2='d->m_68.x = x; d->m_68.y = y; d->m_68.w = w; d->m_68.h = h; '
CC=['vs(c, x, y, w, h); ','vt(c, x, y, w, h); ','c3(c, 0x808c0, (u16)x | (w << 16), (u16)y | (h << 16)); ','c4(c, 0x808c0, (u16)x | (w << 16), (u16)y | (h << 16)); ']
for g in GT:
 for s1 in S1:
  for cc in CC:
   for dt in ('d->s.m_2676 = 1; ',):
    for o in itertools.permutations((s1,S2,cc,dt)):
     V.append(h+'void f(Dv* d, const Ar* a, Hd* q) { Cu* c = (Cu*)(q->m_8 + 8); '+g+''.join(o)+'}\n// as ._Z1fP2DvPK2ArP2Hd 00b42020\n')
go('00b42020',V)
