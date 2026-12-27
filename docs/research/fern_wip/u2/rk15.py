from rf1 import *
import tryd
s0=open(S+'/u2/rk1.py').read() if 0 else ''
h='''#include "wkc2.h"
struct Sb { u32 z[15]; }; struct Qi { u32 a, b, c, d; };
extern "C" { u32 fn_00b31d50(void*); void* fn_00b2e4dc(u32, u32); void fn_00b2e380(void*, u32); u32 fn_00b31d7c(void*, Qi*, u32, u32); }
extern u32 rw_; extern Sb g_b[31]; extern u64 g_m[3];
u32 rw_; Sb g_b[31]; u64 g_m[3];
Sb* q0(u32 i) { rw_ = 0; return g_b + i; }
'''
V=[];N=[]
LP=['u32 i; for (i = 0; i < k; i++) { if (i == mx) break; out[i] = q[i]; } k = i;','for (u32 i = 0; i < k; i++) { if (i == mx) { k = i; break; } out[i] = q[i]; }','for (u32 i = 0; i < k; i++) { if (mx == i) { fn_00b2e380(q0, n * 16); return i; } out[i] = q[i]; }','u32 i = 0; while (i < k && i != mx) { out[i] = q[i]; i++; } k = i;','u32 i = 0; for (; i < k; i++) { if (i >= mx) break; out[i] = q[i]; } k = i;','u32 i; for (i = 0; i < k; i++) { if (i == mx) { k = i; break; } Qi t = q[i]; out[i] = t; }','u32 i; for (i = 0; i != k; i++) { if (i == mx) { k = i; break; } out[i] = q[i]; }','if (k > 0) { u32 i = 0; do { if (i == mx) { k = i; break; } out[i] = q[i]; i++; } while (i < k); }']
for l in LP:
 for q in ('Qi* q0 = (Qi*)fn_00b2e4dc(n * 16, 16); Qi* q = q0; ','void* q0 = fn_00b2e4dc(n * 16, 16); Qi* q = (Qi*)q0; '):
  for cp in (0,1):
   ll=l if not cp else l.replace('out[i] = q[i];','cp(out[i], q[i]);')
   V.append(h+'static inline void cp(Qi& d, const Qi& s) { u32 a = s.a, b = s.b, c = s.c, e = s.d; d.d = e; d.a = a; d.b = b; d.c = c; }\nu32 f(u32 x, Qi* out, u32 mx) { if (x > 31) '+TW+' Sb* b = g_b + x; u32 n = fn_00b31d50(b) + 16; '+q+'u32 k = fn_00b31d7c(b, (Qi*)q0, n, 0); '+ll+' fn_00b2e380(q0, n * 16); return k; }\n// as ._Z1fjP2Qij 00b2e890\n'); N.append((l[:60],cp,q[:5]))
r=tryd.score('00b2e890',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1800]); open(S+'/keep/qz_00b2e890.cpp','w').write(V[i])
