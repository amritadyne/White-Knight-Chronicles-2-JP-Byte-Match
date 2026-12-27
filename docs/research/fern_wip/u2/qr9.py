exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
CY='struct Cb { u32 m_0, m_4; u32 p; };\n'; CP='struct Cb { u32 m_0, m_4; u32* p; };\n'
def cur(n):
    return [(CY,'u32 z = c->p; c->p = z + %d; u32* q = (u32*)z; %%s'%(4*n)),(CY,'u32 z = c->p; u32* q = (u32*)z; c->p = z + %d; %%s'%(4*n)),(CY,'u32 z = c->p; u32* q = (u32*)z; %%s c->p = z + %d;'%(4*n)),(CY,'u32 z = c->p; u32* q = (u32*)z; %%s c->p += %d;'%(4*n)),
     (CP,'u32 z = *(u32*)&c->p; u32* q = (u32*)z; %%s *(u32*)&c->p = z + %d;'%(4*n)),(CP,'u32* q = c->p; %%s c->p = q + %d;'%n),(CP,'u32* q = c->p; c->p = q + %d; %%s'%n)]
O=[]
for pd in ('int','u32','u32*'):
 h='struct S8 { u16 a, b; };  struct Rs { char z[52]; %s m_52; };\n'%pd
 for cy,pp in cur(3):
  K='*(%s*)s'%pd
  for guard in ('if (d->m_52 == %s) return; d->m_52 = %s; '%(K,K),'%s k = %s; if (d->m_52 == k) return; d->m_52 = k; '%(pd,K)):
   for wr in itertools.permutations(('q[0] = 0x80308;','q[1] = s->a | 512;','q[2] = s->b;')): O.append((h+cy,guard+pp%' '.join(wr)))
A('00b45b80','Rs* d, Cb* c, S8* s','P2RsP2CbP2S8',O,'void',400)
O=[]
h='struct Cv { s8 r, g, b, a; }; struct Ex { u32 m_0, m_4, m_8, m_12; }; struct Dx { char z[336]; Ex e[8]; };\n'
T=['(v->r & 255)','((v->g << 8) & 0xff00)','((v->b << 16) & 0xff0000)','((v->a << 12) & 0xff000)']
X=[('(%s | %s) | (%s | %s)'%(T[0],T[1],T[2],T[3])),('(%s | %s) | (%s | %s)'%(T[0],T[1],T[3],T[2])),('(%s | %s) | (%s | %s)'%(T[3],T[2],T[0],T[1])),('(%s | %s) | (%s | %s)'%(T[2],T[3],T[0],T[1])),('(%s | %s) | (%s | %s)'%(T[2],T[3],T[1],T[0]))]
for cy,pp in cur(2):
 for x in X:
  for wr in ('q[0] = G; q[1] = X;','q[1] = X; q[0] = G;'):
   for g in ('u32 x = %s; '%x,'u32 g = (((n * 32) & 0x1fe0) + 6664) | 0x40000; ',''):
    y=pp%wr
    y=y.replace('X','x' if 'u32 x' in g else x).replace('G','g' if 'u32 g' in g else '((((n * 32) & 0x1fe0) + 6664) | 0x40000)')
    O.append((h+cy,'Ex* e = (Ex*)((char*)((Ex*)d + n) + 336); if (e->m_8 == *(u32*)v) return; e->m_8 = *(u32*)v; '+g+y))
A('00b45e64','Dx* d, Cb* c, u32 n, Cv* v','P2DxP2CbjP2Cv',O,'void',500)
O=[]
for cy,pp in cur(2):
 for m in ('(((mx & 255) << 7) | (mn << 19)) | ((a & 255) << 4) | (e << 31)',):
  V=[]
  A1,B1,C1,D1='((mx << 7) & 0x7fff80)','(mn << 19)','((a << 4) & 0xff0)','(e << 31)'
  for p in itertools.permutations((A1,B1,C1,D1)):
   V+=['%s | %s | %s | %s'%p]
  for x in V:
   for wr in ('q[0] = G; q[1] = X;','q[1] = X; q[0] = G;'):
    for G in ('(((i << 5) & 0x1fe0) + 6668) | 0x40000',):
     O.append((cy,(pp%wr).replace('X',x).replace('G',G)))
A('00b45f44','void*, Cb* c, u32 i, u32 e, u32 mn, u32 mx, u32 a','PvP2Cbjjjjj',O,'void',500)
