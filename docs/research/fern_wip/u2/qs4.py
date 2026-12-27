exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
CP='struct Cb { u32 m_0, m_4; u32* p; };\n'
def cur(n): return ['u32* q = c->p; %%s c->p = q + %d;'%n,'u32* q = c->p; c->p = q + %d; %%s'%n]
O=[]
for ct in ('s8','u8'):
 h='union Cv { struct { %s r, g, b, a; }; u32 v; }; struct Ex { u32 m_0, m_4; Cv m_8; u32 m_12; }; struct Dx { char z[336]; Ex e[8]; };\n'%ct+CP
 T=['(v->r & 255)','((v->g << 8) & 0xff00)','((v->b << 16) & 0xff0000)','((v->a << 12) & 0xff000)']
 T2=['v->r','v->g << 8','v->b << 16','v->a << 12']; T3=['r','(g << 8)','(b << 16)','(a << 12)']
 for TT,pr in ((T,''),(T2,''),(T3,'u32 r = v->r, g = v->g, b = v->b, a = v->a; '),(T3,'u8 r = v->r, g = v->g, b = v->b, a = v->a; '),(T3,'u8 a = v->a, b = v->b, g = v->g, r = v->r; ')):
  for pp in cur(2):
   for p in itertools.permutations(range(4)):
    for sh in ('%s | %s | %s | %s','(%s | %s) | (%s | %s)'):
     x=sh%tuple(TT[i] for i in p)
     O.append((h,'Ex* e = (Ex*)((char*)((Ex*)d + n) + 336); if (e->m_8.v == v->v) return; e->m_8.v = v->v; u32 y = (((n * 32) & 0x1fe0) + 6664) | 0x40000; '+pr+'u32 x = '+x+'; '+(pp%'q[0] = y; q[1] = x;')))
A('00b45e64','Dx* d, Cb* c, u32 n, Cv* v','P2DxP2CbjP2Cv',O,'void',500)
O=[]
bdy=' '.join('q[%d] = v[%d];'%(i,i) for i in range(8))
for ut in ('union B8 { u8 b[8]; u64 v; struct { u32 x, y; }; };','union B8 { struct { u8 b[8]; }; u64 v; struct { u32 x, y; }; };'):
 h=ut+' struct Dx { char z[64]; B8 m_64; };\n'+CP
 for cy in ('B8 u; '+' '.join('u.b[%d] = v->b[%d];'%(i,i) for i in range(8)),'B8 u; for (int i = 0; i < 8; i++) u.b[i] = v->b[i];','B8 u; u8* q1 = u.b; const u8* q2 = v->b; '+' '.join('q1[%d] = q2[%d];'%(i,i) for i in range(8))):
  for w in ('u32 x = v->x, y = v->y; u32* q = c->p; W c->p = q + 4;','u32 x = v->x, y = v->y; u32* q = c->p; u32* r = q + 2; c->p = r + 2; W','u32 x = v->x; u32* q = c->p; c->p = q + 2; q[0] = 0x4031c; q[1] = x; u32 y = v->y; u32* r = c->p; c->p = r + 2; r[0] = 0x4037c; r[1] = y;','u32 x = v->x; u32* q = c->p; q[0] = 0x4031c; q[1] = x; c->p = q + 2; u32 y = v->y; u32* r = c->p; r[0] = 0x4037c; r[1] = y; c->p = r + 2;'):
   w=w.replace('W','q[0] = 0x4031c; q[1] = x; q[2] = 0x4037c; q[3] = y;' if '+ 4' in w else 'q[0] = 0x4031c; q[1] = x; r[0] = 0x4037c; r[1] = y;')
   for vt in ('m_64.v','m_64.v '):
    O.append((h,cy+' if (d->%s == u.v) return; d->%s = u.v; '%(vt,vt)+w)); O.append((h,cy+' if (u.v == d->%s) return; d->%s = u.v; '%(vt,vt)+w)); O.append((h,cy+' if (d->m_64.v == u.v) return; d->m_64 = u; '+w))
A('00b45d0c','Dx* d, Cb* c, B8* v','P2DxP2CbP2B8',O,'void',900)
