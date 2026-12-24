import sys,os,itertools
import nc9; from nc9 import *
F.clear()
from mam import main
H3=H2+'static inline void w1(void* d, u32 o, u32 n) { u8* a = (u8*)d; for (u32 i = 0; i < n; i++) a[o + i] = 0; }\nstatic inline void vh(void* d, const u8* s, u32 o, u32 n) { u8* a = (u8*)d; for (u32 i = 0; i < n; i++) a[i] = s[o + i]; }\nstatic inline void vj(void* d, Cx* c, u32 n) { u8* a = (u8*)d; for (u32 i = 0; i < n; i++) a[i] = c->b[i]; }\nstatic inline void vk(void* d, const Cx* c, u32 n) { u8* a = (u8*)d; if (n) { const u8* s = c->b; for (u32 i = 0; i < n; i++) a[i] = s[i]; } }\nstatic inline void vl(u8* a, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) a[i] = s[i]; }\n'
zz=['for (int i = 0; i < 64; i++) c->b[i] = 0;','for (int i = 0; i < 64; i++) *(i + c->b) = 0;','for (int i = 0; i < 64; i++) *(i + (u8*)c + 48) = 0;','w1(c, 48, 64);','for (u32 i = 0; i < 64; i++) *(&c->b[0] + i) = 0;','{ u32 a = (u32)c; for (u32 i = 0; i < 64; i++) *(u8*)(i + a + 48) = 0; }','for (int i = 0; i < 64; i++) (&c->b[i])[0] = 0;','for (int i = 0; i < 64; i++) { c->b[i] = c->done - 1; }']
P=[]
for w,cc,lt,z in itertools.product(('u8 w[64];','signed char w[64];'),('vm(w, c->b, n);','vt(w, c->b, n);','vh(w, (u8*)c, 48, n);','vj(w, c, n);','vk(w, c, n);','if (n) { const u8* s = c->b; vc(w, s, n); }','vc(w, c->b, n);'),('u16','u32'),zz):
  s=SA+CX(9)+H3+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, u8* o) { %s if (!c || !o) return 0x80f00001; if (!c->done) { '%w
  s+='%s n = c->len; vz(w, 16); %s w[n] = 0x80; if (n >= 56) { fn((u8*)w, c); vz(w, 16); } %s fn((u8*)w, c); c->done = 1; %s } vc(o, c->h, 32); return 0; }'%(lt,cc,'for (int i = 0; i < 8; i++) ((u8*)w)[56 + i] = (u8)((c->total << 3) >> (56 - i * 8));',z)
  P.append(s)
C('00b8a930','P2CxPh',*P)
if __name__=='__main__': main()
