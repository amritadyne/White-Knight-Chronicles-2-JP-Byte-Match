import sys,os,itertools
import nc7; from nc7 import *
F.clear()
from mam import main
P=[]
H2=HV+E_+'static inline void vg(void* d, const void* s, u32 n) { if (n) { u8* a = (u8*)d; const u8* b = (const u8*)s; for (u32 i = 0; i < n; i++) a[i] = b[i]; } }\n#define vm(d, s, n) { u32 nn = n; if (nn) vc(d, s, nn); }\n#define vt(d, s, n) { if (n) vc(d, s, n); }\nstatic inline void v0(void* d, u32 n) { signed char* a = (signed char*)d; for (u32 i = 0; i < n; i++) *(a + i) = 0; }\n'
for w,cc,lt,zz,nn in itertools.product(('u8 w[64];','signed char w[64];','u32 w[16];'),('vg(w, c->b, n);','vm(w, c->b, n);','vt(w, c->b, n);','vm(w, c->b, c->len);'),('u16','u32','int'),('vb(c->b, 64);','for (int i = 0; i < 64; i++) c->b[i] = 0;','for (u32 i = 0; i < 64; i++) *(c->b + i) = 0;','v0(c->b, 64);','for (u32 i = 0; i < 64; i++) *((u8*)c + 48 + i) = 0;','for (int i = 0; i != 64; ++i) i[c->b] = 0;','{ u32 i = 0; do { c->b[i] = 0; i++; } while (i < 64); }'),('w[n]','w[(int)n]','*(w + n)')):
  if 'u32 w' in w: nn=nn.replace('w','((u8*)w)')
  s=SA+CX(9)+H2+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, u8* o) { %s if (!c || !o) return 0x80f00001; if (!c->done) { '%w
  s+='%s n = c->len; vz(w, 16); %s %s = 0x80; if (n >= 56) { fn((u8*)w, c); vz(w, 16); } %s fn((u8*)w, c); c->done = 1; %s } vc(o, c->h, 32); return 0; }'%(lt,cc,nn,'for (int i = 0; i < 8; i++) ((u8*)w)[56 + i] = (u8)((c->total << 3) >> (56 - i * 8));',zz)
  P.append(s)
C('00b8a930','P2CxPh',*P)
if __name__=='__main__': main()
