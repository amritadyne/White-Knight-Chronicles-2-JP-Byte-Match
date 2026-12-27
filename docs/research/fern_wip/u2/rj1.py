from rf1 import *
A='00b2e890'; V=[]
h='''#include "wkc2.h"
struct Sb { u32 z[15]; }; struct Gm { u32 rw; Sb b[31]; u64 m[3]; };
struct Qi { u32 a, b, c, d; };
extern "C" { int fn_00b31d50(void*); void* fn_00b2e4dc(u32, u32); void fn_00b2e380(void*, u32); u32 fn_00b31d7c(void*, Qi*, u32, u32); }

Gm g_01550498_;
struct Av { Qi* p; u32 n; Av(u32 k) : n(k) { p = (Qi*)fn_00b2e4dc(n * 16, 16); } void fr() { fn_00b2e380(p, n * 16); } };
'''
LP=['u32 i; for (i = 0; i < k; i++) { if (i == mx) break; out[i] = q[i]; } k = i;','for (u32 i = 0; i < k; i++) { if (i == mx) { k = i; break; } out[i] = q[i]; }','for (u32 i = 0; i < k; i++) { if (mx == i) { fn_00b2e380(a, n * 16); return i; } out[i] = q[i]; }','Qi* s = q; Qi* o = out; for (u32 i = 0; i < k; i++) { if (i == mx) { k = i; break; } *o++ = *s++; }']
for l in LP:
 for cp in ('out[i] = q[i];','cp(out[i], q[i]);','cp(&out[i], &q[i]);'):
  for z in ('u32','int'):
   ll=l.replace('out[i] = q[i];',cp).replace('fn_00b2e380(a,','fn_00b2e380(q,')
   for st in ('u32 n = fn_00b31d50(b) + 16; ','int n = fn_00b31d50(b) + 16; '):
     V.append(h+'static inline void cp(Qi& d, const Qi& s) { d.a = s.a; d.b = s.b; d.c = s.c; d.d = s.d; } static inline void cp(Qi* d, const Qi* s) { d->d = s->d; d->a = s->a; d->b = s->b; d->c = s->c; }\nu32 f(u32 x, Qi* out, %s mx) { if (x > 31) '%z+TW+' Sb* b = &g_01550498_.b[x]; '+st+'Qi* q = (Qi*)fn_00b2e4dc(n * 16, 16); u32 k = fn_00b31d7c(b, q, n, 0); '+ll+' fn_00b2e380(q, n * 16); return k; }\n// as ._Z1fjP2Qi%s 00b2e890\n'%{'u32':'j','int':'i'}[z])
W=[v for v in V]
r,D=bat.score(A,W,fl=['-O2'],n=1) if 0 else (None,None)
try2(A,V,1500)
print('----'); W=[]; seen=0
for i in sorted(range(len(V)),key=lambda i:0)[24:]:
  v=V[i].replace('&g_01550498_.b[x]','g_01550498_.b + x')
  W.append(v)
  W.append(v.replace('Qi* q = (Qi*)fn_00b2e4dc(n * 16, 16);','void* q0 = fn_00b2e4dc(n * 16, 16); Qi* q = (Qi*)q0;').replace('fn_00b2e380(q, n * 16)','fn_00b2e380(q0, n * 16)').replace('fn_00b31d7c(b, q,','fn_00b31d7c(b, (Qi*)q0,'))
  W.append(v.replace('void* fn_00b2e4dc','u32 fn_00b2e4dc').replace('Qi* q = (Qi*)fn_00b2e4dc(n * 16, 16);','u32 q0 = fn_00b2e4dc(n * 16, 16); void* q1 = (void*)q0; Qi* q = (Qi*)q0;').replace('fn_00b2e380(q, n * 16)','fn_00b2e380(q1, n * 16)').replace('fn_00b31d7c(b, q,','fn_00b31d7c(b, (Qi*)q1,').replace('p = (Qi*)fn','p = (Qi*)(u32)fn'))
g3(A,W,1500,['-O2'],'u2')
