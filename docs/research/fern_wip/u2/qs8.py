exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
CP='struct Cb { u32 m_0, m_4; u32* p; };\n'
def cur(n): return ['u32* q = c->p; %%s c->p = q + %d;'%n,'u32* q = c->p; c->p = q + %d; %%s'%n]
O=[]
h0='extern "C" { struct Tb; extern u16* g_011be370_[]; extern u32 g_011be370_a_; }\n'
for tb in ('struct Tt { char z[30]; u16 w[256]; }; extern "C" { extern Tt* g_011be370_; }\n','struct Tt { char z[30]; u16 w[256]; }; extern "C" { extern Tt g_011be370_; }\n'):
 ar='->' if 'Tt* g' in tb else '.'
 for u in ('u16','s16'):
  h=tb+'union S8 { struct { u8 a, b; }; %s v; }; struct Rs { char z[50]; S8 m_50; };\n'%u+CP
  A1='g_011be370_%sw[s->a]'%ar; B1='g_011be370_%sw[s->b]'%ar
  for pre,x in (('','%s | %s << 16'%(A1,B1)),('u32 x = %s | %s << 16; '%(A1,B1),'x'),('u32 b = %s, a = %s; '%(B1,A1),'a | b << 16'),('u32 a = %s, b = %s; '%(A1,B1),'a | b << 16'),('u16 b = %s, a = %s; '%(B1,A1),'a | b << 16'),('u16 a = %s, b = %s; '%(A1,B1),'a | b << 16'),('u32 x = %s << 16 | %s; '%(B1,A1),'x')):
   for pp in cur(2):
    for wr in ('q[0] = 0x40320; q[1] = X;','q[1] = X; q[0] = 0x40320;'):
     for bo in (0,1):
      g='if (d->m_50.v == s->v) return; d->m_50.v = s->v; '
      O.append((h,g+pre+(pp%wr).replace('X',x)))
A('00b45c4c','Rs* d, Cb* c, S8* s','P2RsP2CbP2S8',O,'void',600)
O=[]
for x in itertools.permutations(('((mx << 7) & 0x1ffff80)','(mn << 19)','((a << 4) & 0xff0)','(e << 31)')):
 for tt in ('u32','u8'):
  for sh in ('%s | %s | %s | %s','(%s | %s) | (%s | %s)','%s | (%s | %s) | %s'):
   X=sh%x
   for g in ('(((i << 5) & 0x1fe0) + 6668) | 0x40000',):
    for pre in ('u32 y = %s; u32 x = %s; '%(g,X),'u32 x = %s; u32 y = %s; '%(X,g)):
     for pp in cur(2):
      O.append((CP,pre+pp%'q[0] = y; q[1] = x;'))
A('00b45f44','void* d, Cb* c, u32 i, u32 e, u32 mn, u32 mx, u32 a','PvP2Cbjjjjj',O,'void',600)
