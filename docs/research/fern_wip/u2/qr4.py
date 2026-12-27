exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
for cu in ('u32* p = c->m_8; c->m_8 = p + 2; p[1] = x; p[0] = g;','u32* p = c->m_8; p[0] = g; p[1] = x; c->m_8 = p + 2;'):
  h='struct Cv { s8 r, g, b, a; }; struct Ex { u32 m_0, m_4, m_8, m_12; }; struct Dx { char z[336]; Ex e[8]; }; struct Cb { u32 m_0, m_4; u32* m_8; };\nstatic inline void em(Cb* c, u32 g, u32 x) { %s }\n'%(cu,)
  for xx in ('(u8)v->r | (u8)v->g << 8 | ((u8)v->a << 12 | (u8)v->b << 16)','((u8)v->r | (u8)v->g << 8) | ((u8)v->b << 16 | (u8)v->a << 12)','(v->r & 255) | (v->g & 255) << 8 | (v->b & 255) << 16 | (v->a & 255) << 12','(u8)v->r | (u8)v->g << 8 | (u8)v->b << 16 | (u8)v->a << 12'):
   for ee in ('Ex* e = &d->e[n];','Ex* e = (Ex*)((u32)d + n * 16 + 336);','Ex* e = (Ex*)(n * 16 + (u32)d + 336);','Ex* e = (Ex*)((char*)((Ex*)d + n) + 336);'):
    for g in ('(((n * 32) & 0x1fe0) + 6664) | 0x40000','((u8)n * 32 + 6664) | 0x40000'):
     O.append((h,ee+' if (e->m_8 == *(u32*)v) return; e->m_8 = *(u32*)v; em(c, %s, %s);'%(g,xx)))
     O.append((h,ee+' u32 k = *(u32*)v; if (e->m_8 == k) return; e->m_8 = k; em(c, %s, %s);'%(g,xx)))
A('00b45e64','Dx* d, Cb* c, u32 n, Cv* v','P2DxP2CbjP2Cv',O,'void',500)
O=[]
CP=' '.join('q[%d] = v[%d];'%(i,i) for i in range(8))
for cu in ('u32* p = c->m_8; c->m_8 = p + 2; p[1] = x; p[0] = g;','u32* p = c->m_8; p[0] = g; p[1] = x; c->m_8 = p + 2;'):
 for ty in ('u8','char'):
  h='struct Dx { char z[64]; u64 m_64; }; struct Cb { u32 m_0, m_4; u32* m_8; };\nstatic inline void em(Cb* c, u32 g, u32 x) { %s }\nstatic inline void cp(%s* q, const %s* v) { %s }\n'%(cu,ty,ty,CP)
  for b in ('u64 u; cp((%s*)&u, v); if (d->m_64 == u) return; d->m_64 = u; '%ty,'u64 u; cp((%s*)&u, v); if (d->m_64 != u) { d->m_64 = u; '%ty):
   for e in ('em(c, 0x4031c, ((u32*)v)[0]); em(c, 0x4037c, ((u32*)v)[1]);','u32* p = c->m_8; p[1] = ((u32*)v)[0]; p[0] = 0x4031c; p[3] = ((u32*)v)[1]; p[2] = 0x4037c; c->m_8 = p + 4;','u32* p = c->m_8; u32* e = p + 2; c->m_8 = p + 4; p[1] = ((u32*)v)[0]; p[0] = 0x4031c; e[1] = ((u32*)v)[1]; e[0] = 0x4037c;','u32* p = c->m_8; u32 b = ((u32*)v)[1]; u32* e = p + 2; c->m_8 = p + 4; p[1] = ((u32*)v)[0]; p[0] = 0x4031c; e[1] = b; e[0] = 0x4037c;'):
    O.append((h,b+e+(' }' if '{' in b else '')))
A('00b45d0c','Dx* d, Cb* c, const %s* v'%'u8','P2DxP2CbPKh',[o for o in O if 'const u8' in o[0]],'void',700)
