exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
CP='struct Cb { u32 m_0, m_4; u32* p; };\n'
def cur(n): return ['u32* q = c->p; %%s c->p = q + %d;'%n,'u32* q = c->p; c->p = q + %d; %%s'%n]
O=[]
h='struct Tt { char z[30]; u16 w[256]; }; extern "C" { extern Tt g_011be370_; extern u16 g_011be370b_[] __asm__("g_011be370_"); }\nunion S8 { struct { XX a, b; }; u16 v; }; struct Rs { char z[50]; S8 m_50; };\nstatic inline const u16* tb() { return g_011be370_.w; }\nstatic inline u32 lk(u8 i) { return g_011be370_.w[i]; }\n'+CP
for ty in ('u8','s8'):
 for ix in ('((Tt*)((u16*)&g_011be370_ + (u8)%s))->w[0]','((Tt*)((char*)&g_011be370_ + (u8)%s * 2))->w[0]','tb()[(u8)%s]','*(g_011be370_.w + (u8)%s)','*((u8)%s + g_011be370_.w)','(&g_011be370_.w[0])[(u8)%s]','lk(%s)','g_011be370b_[(u8)%s + 15]','(g_011be370b_ + 15)[(u8)%s]','*(u16*)((char*)&g_011be370_ + ((%s << 1) & 0x1fe) + 30)','*(u16*)((char*)&g_011be370_ + ((%s & 255) << 1) + 30)'):
  A1=ix%'s->a'; B1=ix%'s->b'
  for pre,x in (('u32 x = %s | %s << 16; '%(A1,B1),'x'),('u32 b = %s, a = %s; '%(B1,A1),'a | b << 16'),('u32 a = %s, b = %s; '%(A1,B1),'a | b << 16'),('u32 x = %s << 16 | %s; '%(B1,A1),'x')):
   for pp in cur(2):
     for wr in ('q[0] = 0x40320; q[1] = X;','q[1] = X; q[0] = 0x40320;'):
      g='if (d->m_50.v == s->v) return; d->m_50.v = s->v; '
      O.append((h.replace('XX',ty),g+pre+(pp%wr).replace('X',x)))
A('00b45c4c','Rs* d, Cb* c, S8* s','P2RsP2CbP2S8',O,'void',600)
O=[]
E1,E2,E3,E4='((mx << 7) & 0x7fff80)','(mn << 19)','((a << 4) & 0xff0)','(e << 31)'
Y='(((i << 5) & 0x1fe0) + 6668) | 0x40000'
for ps in itertools.permutations((E1,E2)):
 for th in ('x = x | %s;'%E3,'x = %s | x;'%E3,'x |= %s;'%E3):
  for fo in ('x = x | %s;'%E4,'x = %s | x;'%E4):
   xs='u32 x = %s | %s; %s %s '%(ps[0],ps[1],th,fo); ys='u32 y = %s; '%Y
   xs2='u32 x = %s | %s; %s '%(ps[0],ps[1],th)
   for pre in (xs+ys,ys+xs,xs2+ys+fo+' ',xs2+fo.replace('x =','u32 x3 =')+ys):
    for pp in cur(2):
     for wr in ('q[0] = y; q[1] = X;','q[1] = X; q[0] = y;'):
      O.append((CP,pre+(pp%wr).replace('X','x3' if 'x3' in pre else 'x')))
      O.append((CP,pre.replace(ys,'')+(pp%wr).replace('X','x3' if 'x3' in pre else 'x').replace('y',Y)))
A('00b45f44','void* d, Cb* c, u32 i, u32 e, u32 mn, u32 mx, u32 a','PvP2Cbjjjjj',O,'void',600)
