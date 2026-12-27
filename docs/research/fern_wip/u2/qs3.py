exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
CP='struct Cb { u32 m_0, m_4; u32* p; };\n'
def cur(n): return ['u32* q = c->p; %%s c->p = q + %d;'%n,'u32* q = c->p; c->p = q + %d; %%s'%n]
O=[]
for ab in (('','(s->a | 512)','s->b'),('u32 a = s->a | 512; u32 b = s->b; ','a','b'),('u32 a = s->a, b = s->b; ','(a | 512)','b')):
 for pp in cur(3):
  for wr in itertools.permutations(('q[0] = 0x80308;','q[1] = A;','q[2] = B;')):
   for u in ('u32','int'):
    O.append(('union S8 { struct { u16 a, b; }; %s v; }; struct Rs { char z[52]; S8 m_52; };\n'%u+CP,'if (d->m_52.v == s->v) return; d->m_52.v = s->v; '+ab[0]+pp%' '.join(wr).replace('A',ab[1]).replace('B',ab[2])))
A('00b45b80','Rs* d, Cb* c, S8* s','P2RsP2CbP2S8',O,'void',400)
O=[]
for ct in ('s8','u8'):
 h='union Cv { struct { %s r, g, b, a; }; u32 v; }; struct Ex { u32 m_0, m_4; Cv m_8; u32 m_12; }; struct Dx { char z[336]; Ex e[8]; };\n'%ct+CP
 T=['(v->r & 255)','((v->g << 8) & 0xff00)','((v->b << 16) & 0xff0000)','((v->a << 12) & 0xff000)']
 T2=['v->r','v->g << 8','v->b << 16','v->a << 12']
 for TT in (T,T2):
  for pp in cur(2):
   for p in itertools.permutations(range(4)):
    for sh in ('%s | %s | %s | %s','(%s | %s) | (%s | %s)'):
     x=sh%tuple(TT[i] for i in p)
     for wr in ('q[1] = X; q[0] = Y;','q[0] = Y; q[1] = X;'):
      O.append((h,'Ex* e = (Ex*)((char*)((Ex*)d + n) + 336); if (e->m_8.v == v->v) return; e->m_8.v = v->v; '+(pp%wr).replace('X',x).replace('Y','((((n * 32) & 0x1fe0) + 6664) | 0x40000)')))
A('00b45e64','Dx* d, Cb* c, u32 n, Cv* v','P2DxP2CbjP2Cv',O,'void',500)
