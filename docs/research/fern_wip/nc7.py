import sys,os,itertools
import nc6; from nc6 import *
B={k:[body(s) for l,s in v] for k,v in F.items()}
F.clear()
from mam import main
P=[]
s0=B['00b8a748'][1]
HV='static inline void vc(void* d, const void* s, u32 n) { u8* a = (u8*)d; const u8* b = (const u8*)s; for (u32 i = 0; i < n; i++) a[i] = b[i]; }\nstatic inline void vs(void* d, const void* s, u32 n) { signed char* a = (signed char*)d; const signed char* b = (const signed char*)s; for (u32 i = 0; i < n; i++) a[i] = b[i]; }\nstatic inline void vz(void* d, u32 n) { u32* a = (u32*)d; for (u32 i = 0; i < n; i++) a[i] = 0; }\nstatic inline void vb(void* d, u32 n) { u8* a = (u8*)d; for (u32 i = 0; i < n; i++) a[i] = 0; }\n'
for i in range(0,7):
  t=B['00b8a748'][i].replace('int f(Cx*',HV+'int f(Cx*')
  b=t[t.index('else {'):t.index('p += 64;')]
  for w in ('u8 w[64];','u32 w4[16];','signed char w1[64];','struct { u8 b[64]; } ws;','union { u8 b[64]; u32 v[16]; } ws;'):
   for nb in ('else { vc(W0, p, 64); ','else { vs(W0, p, 64); ',b):
    u=t.replace(b,nb)
    if w!='u8 w[64];':
      nm=w.split()[-1].split('[')[0].rstrip(';') if '}' not in w else 'ws'
      u=u.replace('u8 w[64];',w).replace('fn(w, c)','fn((u8*)%s, c)'%('w4' if 'w4' in w else 'w1' if 'w1' in w else '&ws'))
      full='w4' if 'w4' in w else 'w1' if 'w1' in w else '&ws'
      u=u.replace('W0',full)
      k=u.index('int f(Cx'); import re
      u=u[:k]+re.sub(r'\bw\b','((u8*)%s)'%full,u[k:])
    P.append(u.replace('W0','w'))
C('00b8a748','P2CxPKhj',*dict.fromkeys(P))
P=[]
for w,cc,lt,o1,zz,ln in itertools.product(('u8 w[64];','u32 w[16];','union { u8 b[64]; u32 v[16]; } wu; ','signed char w[64];'),('vc(W, c->b, n);','vs(W, c->b, n);','{ u8* d = (u8*)W; const u8* s = c->b; if (n) for (u32 i = 0; i < n; i++) d[i] = s[i]; }'),('u16','u32'),('vc(o, c->h, 32);','vc(o, c, 32);'),('vb(c->b, 64);','for (int i = 0; i < 64; i++) c->b[i] = 0;','{ u8* q = c->b; for (u32 i = 0; i < 64; i++) q[i] = 0; }'),(0,1)):
  s=SA+CX(9)+HV+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, u8* o) { %s if (!c || !o) return 0x80f00001; if (!c->done) { '%w
  s+='%s n = c->len; vz(W, 16); %s ((u8*)W)[n] = 0x80; if (n >= 56) { fn((u8*)W, c); vz(W, 16); } %s fn((u8*)W, c); c->done = 1; %s } %s return 0; }'%(lt,cc,'for (int i = 0; i < 8; i++) ((u8*)W)[56 + i] = (u8)((c->total << 3) >> (56 - i * 8));' if ln==0 else '{ u8* e = (u8*)W + 56; for (int i = 0; i < 8; i++) e[i] = (u8)((c->total << 3) >> (56 - i * 8)); }',zz,o1)
  P.append(s.replace('W','&wu' if 'union' in w else 'w'))
C('00b8a930','P2CxPh',*P)
if __name__=='__main__': main()
