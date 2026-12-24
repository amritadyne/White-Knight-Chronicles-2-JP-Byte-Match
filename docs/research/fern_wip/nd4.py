import sys,os,itertools
import nd3; from nd3 import *
F.clear()
from mam import main
P=[]
for T,m,z,o in itertools.product(('int','u32'),range(8),('c->b[i] = 0;','((s8*)c->b)[i] = 0;','((u8*)c)[48 + i] = 0;'),('c->done = 1; %s','{ s8* q = (s8*)c->b; c->done = 1; %s }')):
  if 'q =' in o: z=z.replace('((s8*)c->b)','q').replace('c->b','q')
  a='for (%si = 0; i < 8; i++) w[56 + i] = (u8)((c->total << 3) >> (56 - i * 8));'%('' if m&1 else 'int ')
  b='for (%si = 0; i < 64; i++) %s'%('' if m&2 else 'int ',z)
  g='for (%si = 0; i < 32; i++) o[i] = ((u8*)c->h)[i];'%('' if m&4 else 'u32 ')
  s=SA+CX(9)+H4+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, u8* o) { %s i; u8 w[64]; if (!c || !o) return 0x80f00001; if (!c->done) { '%T
  s+='u32 n = c->len; vz(w, 16); sg(w, c->b, n); w[n] = 0x80; if (n >= 56) { fn((u8*)w, c); vz(w, 16); } %s fn((u8*)w, c); %s } %s return 0; }'%(a,o%b,g)
  P.append(s); P.append(s.replace('= 0; i < 32; i++) o[i] = ((u8*)c->h)[i];','= 0; i < 32; i++) ;vc(o, c->h, 32);').replace('for (u32 i = 0; i < 32; i++) ;','').replace('for (i = 0; i < 32; i++) ;',''))
C('00b8a930','P2CxPh',*dict.fromkeys(P))
P=[]
for T,m,e,o in itertools.product(('int','u32'),range(8),('w[56 + i]','((s8*)w)[56 + i]','x[56 + i]','y[56 + i]'),('{ u8* q = (u8*)c + i * 4; ((u32*)o)[i] = Q; }','{ u8* q = (u8*)&c->h[i]; ((u32*)o)[i] = Q; }','((u32*)o)[i] = ld((u8*)c + i * 4);','((u32*)o)[i] = ld((u8*)&c->h[i]);')):
 for q in ('(q[3] << 24) + (q[2] << 16) + q[0] + (q[1] << 8)','(q[1] << 8) + ((q[3] << 24) + (q[2] << 16) + q[0])'):
  a='for (%si = 0; i < 8; i++) %s = (u8)((c->total << 3) >> (i * 8));'%('' if m&1 else 'int ',e)
  if 'x[' in e: a='{ u8* x = w; %s }'%a
  if 'y[' in e: a='{ s8* y = (s8*)w; %s }'%a
  b='for (%si = 0; i < 64; i++) c->b[i] = 0;'%('' if m&2 else 'int ')
  g='for (%si = 0; i < 4; i++) %s'%('' if m&4 else 'u32 ',o.replace('Q',q))
  s=SA+CX(5)+H4+MD+'static inline u32 ld(const u8* q) { return %s; }\nint f(Cx* c, u8* o) { %s i; u8 w[64] __attribute__((aligned(128))); if (!c || !o) return 0x80f00001; if (!c->done) { '%(q,T)
  s+='u32 n = c->len; vz(w, 16); sg(w, c->b, n); w[n] = 0x80; if (n >= 56) { fn(c, w); vz(w, 16); } %s fn(c, w); c->done = 1; %s } %s return 0; }'%(a,b,g)
  P.append(s)
C('00b8afdc','P2CxPh',*P)
if __name__=='__main__': main()
