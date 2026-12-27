exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
W='struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { W } };\n'
WB=['p[0] = a; p[1] = b; p += 2;','p[1] = b; p[0] = a; p += 2;','u32* q = p; p = q + 2; q[1] = b; q[0] = a;','*p++ = a; *p++ = b;']
T=['(v->r & 255)','((v->g << 8) & 0xff00)','((v->b << 16) & 0xff0000)','((v->a << 12) & 0xff000)']
h='struct Cv { s8 r, g, b, a; }; struct Ex { u32 m_0, m_4, m_8, m_12; }; struct Dx { char z[336]; Ex e[8]; };\n'
for w in WB[:3]:
 for p in itertools.permutations(range(4)):
  for sh in ('%s | %s | %s | %s','(%s | %s) | (%s | %s)'):
   x=sh%tuple(T[i] for i in p)
   O.append((h+W.replace('W }',w+' }'),'Ex* e = (Ex*)((char*)((Ex*)d + n) + 336); if (e->m_8 == *(u32*)v) return; e->m_8 = *(u32*)v; c->w((((n * 32) & 0x1fe0) + 6664) | 0x40000, %s);'%x))
A('00b45e64','Dx* d, Cb* c, u32 n, Cv* v','P2DxP2CbjP2Cv',O,'void',500)
O=[]
for w in WB:
 for ty in ('u8','char'):
  bdy=' '.join('q[%d] = v[%d];'%(i,i) for i in range(8))
  h='struct Dx { char z[64]; u64 m_64; };\nstatic inline void cp(%s* q, const %s* v) { %s }\n'%(ty,ty,bdy)+W.replace('W }',w+' }')
  for cc in ('d->m_64 == u','u == d->m_64'):
   for v1,v2 in (('((u32*)v)[0]','((u32*)v)[1]'),('*(u32*)v','*(u32*)((char*)v + 4)')):
    for e in ('c->w(0x4031c, %s); c->w(0x4037c, %s);'%(v1,v2),'u32 b = %s; c->w(0x4031c, %s); c->w(0x4037c, b);'%(v2,v1)):
     for z in ('if (%s) return; d->m_64 = u; %s','if (%s) return; %s d->m_64 = u;'): O.append((h,'u64 u; cp((%s*)&u, (const %s*)v); '%(ty,ty)+z%(cc,e)))
A('00b45d0c','Dx* d, Cb* c, const void* v','P2DxP2CbPKv',O,'void',900)
