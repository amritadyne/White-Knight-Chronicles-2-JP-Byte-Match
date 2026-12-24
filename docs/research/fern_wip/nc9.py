import sys,os,itertools
import nc7,nc8; from nc8 import *
F.clear()
from mam import main
P=[]
for w,cc,lt,zz,nn,o in itertools.product(('u8 w[64];','signed char w[64];','char w[64];'),('vc(w, c->b, n);','vs(w, c->b, n);','vc(w, c->b, c->len);','vg(w, c->b, n);','{ const u8* s = c->b; vc(w, s, n); }'),('u16','u32','int'),('vb(c->b, 64);','for (int i = 0; i < 64; i++) c->b[i] = 0;'),('w[n]','w[(int)n]','w[c->len]'),('vc(o, c->h, 32);',)):
  s=SA+CX(9)+H2+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, u8* o) { %s if (!c || !o) return 0x80f00001; if (!c->done) { '%w
  s+='%s n = c->len; vz(w, 16); %s %s = 0x80; if (n >= 56) { fn((u8*)w, c); vz(w, 16); } %s fn((u8*)w, c); c->done = 1; %s } %s return 0; }'%(lt,cc,nn,'for (int i = 0; i < 8; i++) ((u8*)w)[56 + i] = (u8)((c->total << 3) >> (56 - i * 8));',zz,o)
  P.append(s)
C('00b8a930','P2CxPh',*P)
P=[]
MD='extern "C" { static __attribute__((noinline)) void fn(Cx* c, u8* p) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\n'
for w,cc,lt,zz,nn,o,ln in itertools.product(('u8 w[64] __attribute__((aligned(128)));','signed char w[64] __attribute__((aligned(128)));'),('vc(w, c->b, n);','vg(w, c->b, n);'),('u16','u32','int'),('vb(c->b, 64);','for (int i = 0; i < 64; i++) c->b[i] = 0;'),('w[n]',),('for (u32 i = 0; i < 4; i++) { u8* q = (u8*)c + i * 4; ((u32*)o)[i] = Q; }','for (u32 i = 0; i < 4; i++) { u8* q = (u8*)&c->h[i]; ((u32*)o)[i] = Q; }'),('((u8*)w)[56 + i] = (u8)((c->total << 3) >> (i * 8));',)):
 for q in ('q[0] + (q[1] << 8) + (q[2] << 16) + (q[3] << 24)','(q[3] << 24) + (q[2] << 16) + (q[1] << 8) + q[0]','(q[3] << 24) + (q[2] << 16) + q[0] + (q[1] << 8)'):
  s=SA+CX(5)+H2+MD+'int f(Cx* c, u8* o) { %s if (!c || !o) return 0x80f00001; if (!c->done) { '%w
  s+='%s n = c->len; vz(w, 16); %s %s = 0x80; if (n >= 56) { fn(c, (u8*)w); vz(w, 16); } for (int i = 0; i < 8; i++) %s fn(c, (u8*)w); c->done = 1; %s } %s return 0; }'%(lt,cc,nn,ln,zz,o.replace('Q',q))
  P.append(s)
C('00b8afdc','P2CxPh',*P)
if __name__=='__main__': main()
