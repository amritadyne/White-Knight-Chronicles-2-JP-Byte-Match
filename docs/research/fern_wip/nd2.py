import sys,os,itertools
import nd1; from nd1 import *
F.clear()
from mam import main
H4=H3+'typedef signed char s8;\nstatic inline void sg(void* d, const void* s, u32 n) { if (n) { s8* a = (s8*)d; const s8* b = (const s8*)s; for (u32 i = 0; i < n; i++) a[i] = b[i]; } }\nstatic inline void sk(void* d, const Cx* c, u32 n) { s8* a = (s8*)d; if (n) { const s8* s = (const s8*)c->b; for (u32 i = 0; i < n; i++) a[i] = s[i]; } }\nstatic inline void sh(void* d, const s8* s, u32 o, u32 n) { s8* a = (s8*)d; for (u32 i = 0; i < n; i++) a[i] = s[o + i]; }\nstatic inline void sb(void* d, int v, u32 n) { s8* a = (s8*)d; for (u32 i = 0; i < n; i++) a[i] = v; }\nstatic inline void sq(s8* a, u32 n) { for (u32 i = 0; i < n; i++) a[i] = 0; }\n#define sm(d, s, n) { u32 nn = n; if (nn) vs(d, s, nn); }\n#define st(d, s, n) { if (n) vs(d, s, n); }\n'
cc=('sg(w, c->b, n);','sk(w, c, n);','sh(w, (s8*)c, 48, n);','sm(w, c->b, n);','st(w, c->b, n);','if (n) { const void* s = c->b; vs(w, s, n); }','vs(w, c->b, n);','for (u32 i = 0; i < n; i++) ((s8*)w)[i] = ((s8*)c->b)[i];','for (u32 i = 0; i < n; i++) ((s8*)w)[i] = c->b[i];','{ s8* d = (s8*)w; for (u32 i = 0; i < n; i++) d[i] = c->b[i]; }')
zz=['for (int i = 0; i < 64; i++) c->b[i] = 0;','sb(c->b, 0, 64);','sq((s8*)c->b, 64);','{ s8* q = (s8*)c->b; for (int i = 0; i < 64; i++) q[i] = 0; }','for (int i = 0; i < 64; i++) ((s8*)c->b)[i] = 0;','for (u32 i = 0; i < 64; i++) ((s8*)c)[48 + i] = 0;']
P=[]
for w,c1,lt,z in itertools.product(('u8 w[64];',),cc,('u16','u32'),zz):
  s=SA+CX(9)+H4+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, u8* o) { %s if (!c || !o) return 0x80f00001; if (!c->done) { '%w
  s+='%s n = c->len; vz(w, 16); %s w[n] = 0x80; if (n >= 56) { fn((u8*)w, c); vz(w, 16); } %s fn((u8*)w, c); c->done = 1; %s } vc(o, c->h, 32); return 0; }'%(lt,c1,'for (int i = 0; i < 8; i++) ((u8*)w)[56 + i] = (u8)((c->total << 3) >> (56 - i * 8));',z)
  P.append(s)
C('00b8a930','P2CxPh',*P)
P=[]
MD='extern "C" { static __attribute__((noinline)) void fn(Cx* c, u8* p) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\n'
tt=('for (u32 i = 0; i < 8; i++) w[56 + i] = (u8)((c->total << 3) >> (i * 8));','for (int i = 0; i < 8; i++) w[56 + i] = (u8)((c->total << 3) >> (i << 3));','{ u8* e = w; for (u32 i = 0; i < 8; i++) e[56 + i] = (u8)((c->total << 3) >> (i * 8)); }','for (int i = 0; i < 8; i++) ((s8*)w)[56 + i] = (s8)((c->total << 3) >> (i * 8));','for (u32 i = 0; i < 8; i++) ((s8*)w)[56 + i] = (s8)((c->total << 3) >> (i * 8));','{ s8* e = (s8*)w; for (u32 i = 0; i < 8; i++) e[i + 56] = (s8)((c->total << 3) >> (i * 8)); }')
for c1,z,t,lt in itertools.product(cc,zz[:2],tt,('u16','u32')):
  s=SA+CX(5)+H4+MD+'int f(Cx* c, u8* o) { u8 w[64] __attribute__((aligned(128))); if (!c || !o) return 0x80f00001; if (!c->done) { '
  s+='%s n = c->len; vz(w, 16); %s w[n] = 0x80; if (n >= 56) { fn(c, w); vz(w, 16); } %s fn(c, w); c->done = 1; %s } for (u32 i = 0; i < 4; i++) { u8* q = (u8*)c + i * 4; ((u32*)o)[i] = (q[3] << 24) + (q[2] << 16) + q[0] + (q[1] << 8); } return 0; }'%(lt,c1,t,z)
  P.append(s)
C('00b8afdc','P2CxPh',*P)
if __name__=='__main__': main()
