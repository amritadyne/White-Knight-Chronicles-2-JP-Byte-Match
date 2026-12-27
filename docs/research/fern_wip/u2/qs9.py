exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
CP='struct Cb { u32 m_0, m_4; u32* p; };\n'
def cur(n): return ['u32* q = c->p; %%s c->p = q + %d;'%n,'u32* q = c->p; c->p = q + %d; %%s'%n]
O=[]
h='struct Tt { char z[30]; u16 w[1]; }; extern "C" { extern Tt* g_011be370_; }\nunion S8 { struct { XX a, b; }; u16 v; }; struct Rs { char z[50]; S8 m_50; };\n'+CP
for ty in ('u8','s8'):
 for ix in ('((Tt*)((u16*)g_011be370_ + (u8)%s))->w[0]','((Tt*)((char*)g_011be370_ + (u8)%s * 2))->w[0]','*(u16*)((char*)g_011be370_ + (u8)%s * 2 + 30)','*(u16*)((u8)%s * 2 + (u32)g_011be370_ + 30)','((Tt*)((u8)%s * 2 + (char*)g_011be370_))->w[0]'):
  A1=ix%'s->a'; B1=ix%'s->b'
  for pre,x in (('u32 x = %s | %s << 16; '%(A1,B1),'x'),('u32 b = %s, a = %s; '%(B1,A1),'a | b << 16'),('u32 a = %s, b = %s; '%(A1,B1),'a | b << 16'),('u16 b = %s, a = %s; '%(B1,A1),'a | b << 16'),('u16 a = %s, b = %s; '%(A1,B1),'a | b << 16'),('u32 x = %s << 16 | %s; '%(B1,A1),'x')):
   for pp in cur(2):
     for wr in ('q[0] = 0x40320; q[1] = X;','q[1] = X; q[0] = 0x40320;'):
      g='if (d->m_50.v == s->v) return; d->m_50.v = s->v; '
      O.append((h.replace('XX',ty),g+pre+(pp%wr).replace('X',x)))
A('00b45c4c','Rs* d, Cb* c, S8* s','P2RsP2CbP2S8',O,'void',600)
import bat
for sig,mg in (('void* d, Cb* c, u8 i, bool e, u16 mn, u16 mx, u8 a','PvP2Cbhbtth'),('void* d, Cb* c, u8 i, u32 e, u32 mn, u16 mx, u8 a','PvP2Cbhjjth'),('void* d, Cb* c, u8 i, u8 e, u16 mn, u16 mx, u8 a','PvP2Cbhhtth')):
 O=[]
 for x in itertools.permutations(('(mx << 7)','(mn << 19)','(a << 4)','(e << 31)')):
  for sh in ('%s | %s | %s | %s','(%s | %s) | (%s | %s)','%s | (%s | %s) | %s'):
   X=sh%x
   for g in ('(i * 32 + 6668) | 0x40000',):
    for pre in ('u32 y = %s; u32 x = %s; '%(g,X),'u32 x = %s; u32 y = %s; '%(X,g)):
     for pp in cur(2): O.append((CP,pre+pp%'q[0] = y; q[1] = x;'))
 A('00b45f44',sig,mg,O,'void',600)
