exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
CP='struct Cb { u32 m_0, m_4; u32* p; };\n'
O=[]
h='union Cv { struct { u8 r, g, b, a; }; u32 v; }; struct Ex { u32 m_0, m_4; Cv m_8; u32 m_12; }; struct Dx { char z[336]; Ex e[8]; };\n'+CP
D=['u32 r = v->r;','u32 g = v->g << 8;','u32 b = v->b << 16;','u32 a = v->a << 12;']
for p in itertools.permutations(D):
 for x in ('(r | g) | (a | b)','(r | g) | (b | a)','(a | b) | (r | g)','(b | a) | (r | g)'):
   for pp in ('u32* q = c->p; q[0] = y; q[1] = x; c->p = q + 2;','u32* q = c->p; c->p = q + 2; q[1] = x; q[0] = y;'):
    O.append((h,'Ex* e = (Ex*)((char*)((Ex*)d + n) + 336); if (e->m_8.v == v->v) return; e->m_8.v = v->v; '+'u32 y = (((n * 32) & 0x1fe0) + 6664) | 0x40000; '+' '.join(p)+' u32 x = '+x+'; '+pp))
A('00b45e64','Dx* d, Cb* c, u32 n, Cv* v','P2DxP2CbjP2Cv',O,'void',500)
O=[]
bdy=' '.join('q[%d] = v[%d];'%(i,i) for i in range(8))
h='union B8 { u64 v; struct { u32 x, y; }; u8 b[8]; }; struct Dx { char z[64]; B8 m_64; };\n'+CP+'static inline void cp(u8* q, const u8* v) { %s }\nstatic inline void cv(void* a, const void* b) { u8* q = (u8*)a; const u8* v = (const u8*)b; %s }\n'%(bdy,bdy)
for cy in ('B8 u; cp((u8*)&u, (const u8*)v);','B8 u; cp(u.b, v->b);','u64 u; cp((u8*)&u, v->b);','B8 u; cv(&u, v);','u64 u; cv(&u, v);'):
 un='u' if 'u64' in cy else 'u.v'
 for x in ('u32 x = v->x, y = v->y; ','u32 y = v->y, x = v->x; '):
  for c1 in ('u32* q = c->p; u32* r = q + 2; ',):
   for wr in itertools.permutations(('q[0] = 0x4031c;','q[1] = x;','r[0] = 0x4037c;','r[1] = y;')):
    for tl in (0,1):
     w=x+c1+('c->p = r + 2; ' if tl else '')+' '.join(wr)+('' if tl else ' c->p = r + 2;')
     O.append((h,cy+' if (d->m_64.v == %s) return; d->m_64.v = %s; '%(un,un)+w))
A('00b45d0c','Dx* d, Cb* c, B8* v','P2DxP2CbP2B8',O,'void',900)
