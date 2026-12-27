exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
for cu in ('u32* p = c->m_8; c->m_8 = p + 2; p[1] = x; p[0] = g;','u32* p = c->m_8; p[0] = g; p[1] = x; c->m_8 = p + 2;','volatile u32* p = c->m_8; c->m_8 += 2; p[1] = x; p[0] = g;'):
 for vt in ('u32','int'):
  h='struct Cv { u8 r, g, b, a; }; struct Ex { %s m_0, m_4, m_8, m_12; }; struct Dx { char z[336]; Ex e[8]; }; struct Cb { u32 m_0, m_4; u32* m_8; };\nstatic inline void em(Cb* c, u32 g, u32 x) { %s }\n'%(vt,cu)
  for xx in ('v->r | v->g << 8 | (v->a << 12 | v->b << 16)','(v->r | v->g << 8) | (v->b << 16 | v->a << 12)','v->r | v->g << 8 | v->b << 16 | v->a << 12'):
   for k in ('u32 k = *(%s*)v; if (e->m_8 == k) return; e->m_8 = k;'%vt,'if (e->m_8 == *(%s*)v) return; e->m_8 = *(%s*)v;'%(vt,vt)):
    for g in ('(((n * 32) & 0x1fe0) + 6664) | 0x40000','((u8)n * 32 + 6664) | 0x40000','(6664 + (u8)n * 32) | 0x40000'):
     O.append((h,'Ex* e = &d->e[n]; %s em(c, %s, %s);'%(k,g,xx)))
A('00b45e64','Dx* d, Cb* c, u32 n, Cv* v','P2DxP2CbjP2Cv',O,'void',500)
O=[]
for vt in ('u32',):
 for cu in ('u32* p = c->m_8; c->m_8 = p + 2; p[1] = x; p[0] = g;','u32* p = c->m_8; p[0] = g; p[1] = x; c->m_8 = p + 2;'):
  h='struct B8 { u8 b[8]; }; struct W2 { u32 a, b; }; union Ub { B8 b; u64 d; }; struct Dx { char z[64]; u64 m_64; }; struct Cb { u32 m_0, m_4; u32* m_8; };\nstatic inline void em(Cb* c, u32 g, u32 x) { %s }\n'%cu
  for b in ('Ub u; u.b = *(B8*)v; if (d->m_64 == u.d) return; d->m_64 = u.d; em(c, 0x4031c, v->a); em(c, 0x4037c, v->b);','Ub u; u.b = *(B8*)v; if (d->m_64 == u.d) return; d->m_64 = u.d; u32 q = v->b; em(c, 0x4031c, v->a); em(c, 0x4037c, q);','Ub u; u.b = *(B8*)v; if (d->m_64 == u.d) return; d->m_64 = u.d; u32* p = c->m_8; u32 a = v->a, b = v->b; p[1] = a; p[0] = 0x4031c; p += 2; c->m_8 = p + 2; p[1] = b; p[0] = 0x4037c;'):
   O.append((h,b)); O.append((h.replace('u32* m_8','volatile u32* m_8').replace('u32* p','volatile u32* p'),b.replace('u32* p','volatile u32* p')))
   O.append((h.replace('u32 a, b; };','u32 a, b; }; struct C4 { u8 r, g, b, a; };').replace('struct B8 { u8 b[8]; }','struct B8 { u8 a, b, c, d, e, f, g, h; }'),b))
A('00b45d0c','Dx* d, Cb* c, W2* v','P2DxP2CbP2W2',O,'void',700)
O=[]
h='struct Pc { u32 z[2]; u32* m_8; }; struct Cb { u32 m_0, m_4; Pc* m_8; }; struct Sx { char z[1956]; u8 m_2676; char y[11]; u16 x, y_, w, h; }; struct Dx { char z[68]; u16 x, y, w, h; char q[644]; Tx; };\n'
h='struct Pc { u32 z[2]; u32* m_8; }; struct Cb { u32 m_0, m_4; Pc* m_8; }; struct Sx { char z[2676]; u8 m_2676; char q[11]; u16 x, y, w, h; }; struct Dx { char z[68]; u16 x, y, w, h; char q[644]; Sx s; };\n'
for set1 in ('sx->m_2676 = 1; sx->x = x; sx->y = y; sx->w = w; sx->h = h;','sx->h = h; sx->x = x; sx->y = y; sx->w = w; sx->m_2676 = 1;','sx->x = x; sx->y = y; sx->w = w; sx->h = h; sx->m_2676 = 1;'):
 for em in ('u32* p = c->m_8; p[1] = w << 16 | x; p[2] = h << 16 | y; p[0] = 0x808c0; c->m_8 = p + 3;','u32* p = c->m_8; c->m_8 = p + 3; p[0] = 0x808c0; p[1] = w << 16 | x; p[2] = h << 16 | y;','u32* p = c->m_8; p[2] = h << 16 | y; p[1] = w << 16 | x; c->m_8 = p + 3; p[0] = 0x808c0;'):
  for o in (0,1):
   b=[em.replace('c->m_8','q->m_8'),set1]
   if o: b.reverse()
   for dd in ('d->x = x; d->y = y; d->w = w; d->h = h;','d->h = h; d->x = x; d->y = y; d->w = w;'):
    O.append((h,'Pc* q = (Pc*)((char*)c->m_8 + 8); Sx* sx = &d->s; '+' '.join(b)+' '+dd))
A('00b40ca8','Dx* d, Cb* c, u16 x, u16 y, u16 w, u16 h','P2DxP2Cbtttt',O,'void',900)
O=[]
h='struct Vp { u16 x, y, w, h; float n, f; float s[4], o[4]; }; struct Dx { char z[16]; Vp v; };\n'+stub('void','fn_00b40d28','void*, void*, u16, u16, u16, u16, float, float, const float*, const float*')
for b in ('fn_00b40d28(d, c, v->v.x, v->v.y, v->v.w, v->v.h, v->v.n, v->v.f, v->v.s, v->v.o);','Vp* p = &v->v; fn_00b40d28(d, c, p->x, p->y, p->w, p->h, p->n, p->f, p->s, p->o);'): O.append((h,b))
A('00b41218','void* d, Dx* v, void* c','PvP2DxS_',O,'void',700)
O=[]
for h2 in ('struct Sv { char z[80]; vec_float4 v[128]; }; struct Dx { char z[640]; Sv s; };','struct Sv { char z[720]; vec_float4 v[128]; }; typedef Sv Dx;'):
 h='#include <altivec.h>\n'
