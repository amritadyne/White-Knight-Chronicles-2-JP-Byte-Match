exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
R,Gg,B,AA='v->r & 255','((v->g << 8) & 0xff00)','((v->b << 16) & 0xff0000)','((v->a << 12) & 0xff000)'
for ct in ('s8','u8'):
 for cu in ('u32* p = c->m_8; c->m_8 = p + 2; p[1] = x; p[0] = g;','u32* p = c->m_8; p[0] = g; p[1] = x; c->m_8 = p + 2;'):
  h='struct Cv { %s r, g, b, a; }; struct Ex { u32 m_0, m_4, m_8, m_12; }; struct Dx { char z[336]; Ex e[8]; }; struct Cb { u32 m_0, m_4; u32* m_8; };\nstatic inline void em(Cb* c, u32 g, u32 x) { %s }\n'%(ct,cu,)
  for r in (R,'(u8)v->r'):
   for xx in ('(%s | %s) | (%s | %s)'%(r,Gg,AA,B),'(%s | %s) | (%s | %s)'%(r,Gg,B,AA),'(%s | %s) | (%s | %s)'%(Gg,r,AA,B),'(%s | %s) | (%s | %s)'%(AA,B,r,Gg),'%s | %s | %s | %s'%(r,Gg,B,AA)):
    ee='Ex* e = (Ex*)((char*)((Ex*)d + n) + 336);'
    g='(((n * 32) & 0x1fe0) + 6664) | 0x40000'
    O.append((h,ee+' if (e->m_8 == *(u32*)v) return; e->m_8 = *(u32*)v; em(c, %s, %s);'%(g,xx)))
    O.append((h,ee+' u32 k = *(u32*)v; if (e->m_8 == k) return; e->m_8 = k; em(c, %s, %s);'%(g,xx)))
A('00b45e64','Dx* d, Cb* c, u32 n, Cv* v','P2DxP2CbjP2Cv',O,'void',500)
O=[]
for ty in ('u8','char'):
 for bdy in ('for (int i = 0; i < 8; i++) q[i] = v[i];',' '.join('*q++ = *v++;' for i in range(8)),' '.join('q[%d] = v[%d];'%(i,i) for i in range(8))):
  for ut in ('u64 u;','union { u64 u; u8 b[8]; };','struct { u64 u; };'):
   h='struct Dx { char z[64]; u64 m_64; }; struct Cb { u32 m_0, m_4; u32* m_8; };\nstatic inline void cp(%s* q, const %s* v) { %s }\n'%(ty,ty,bdy)
   for e in ('u32* p = c->m_8; u32 b = ((u32*)v)[1]; u32* e = p + 2; c->m_8 = p + 4; p[1] = ((u32*)v)[0]; p[0] = 0x4031c; e[1] = b; e[0] = 0x4037c;','u32* p = c->m_8; p[0] = 0x4031c; p[1] = ((u32*)v)[0]; c->m_8 = p + 2; p = c->m_8; p[0] = 0x4037c; p[1] = ((u32*)v)[1]; c->m_8 = p + 2;','{ u32* p = c->m_8; p[0] = 0x4031c; p[1] = ((u32*)v)[0]; c->m_8 = p + 2; } { u32* p = c->m_8; p[0] = 0x4037c; p[1] = ((u32*)v)[1]; c->m_8 = p + 2; }','{ u32* p = c->m_8; c->m_8 = p + 2; p[1] = ((u32*)v)[0]; p[0] = 0x4031c; } { u32* p = c->m_8; c->m_8 = p + 2; p[1] = ((u32*)v)[1]; p[0] = 0x4037c; }'):
    for cc in ('d->m_64 == u','u == d->m_64'):
     O.append((h,'%s cp((%s*)&u, (const %s*)v); if (%s) return; d->m_64 = u; %s'%(ut,ty,ty,cc,e)))
A('00b45d0c','Dx* d, Cb* c, const void* v','P2DxP2CbPKv',O,'void',900)
