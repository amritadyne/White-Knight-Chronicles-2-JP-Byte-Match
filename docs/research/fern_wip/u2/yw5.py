from alt import *
h='''#include "wkc2.h"
struct Tb { int a, b; }; struct Ts { int on; Tb* p; int n; }; extern "C" { extern const Tb g_013548dc_[]; extern Ts g_0153abc4_; int fn_00aa8158(const void*, const void*); Tb* fn_00aa6780(int, int); void fn_00bc9690(void*, u32, u32, int (*)(const void*, const void*)); void fn_00aa8188(); }
static inline int cnt(const Tb* s) { int n = 0; while (s->a) { n++; s++; } return n; }
int f() { %s }
// as ._Z1fv 00aa81d8
'''
V=[]
T='g_0153abc4_'
for g in ('g_013548dc_',):
 for cn in ('for (i = 0; G[i].a; i++) T.n++;','for (i = 0; G[i].a; i++) n++; T.n = n;','while (G[i].a) { i++; T.n++; }','T.n = cnt(G);'):
  for sz in ('i','T.n'):
   for cp in ('for (int j = 0; G[j].a; j++) d[j] = G[j];','int j = 0; if (G[0].a) do { d[j] = G[j]; j++; } while (G[j].a);','for (int j = 0; G[j].a; j++) T.p[j] = G[j];'):
    for al in ('Tb* d = fn_00aa6780(SZ * 8, 1); T.p = d; if (!d)','Tb* d = (T.p = fn_00aa6780(SZ * 8, 1)); if (!d)'):
     b='int i = 0; int n = 0; T.on = 1; T.p = 0; T.n = 0; '+cn+' '+al.replace('SZ',sz)+' { fn_00aa8188(); return 0; } '+cp+' fn_00bc9690(d, T.n, 8, fn_00aa8158); return 1;'
     V.append(h%b.replace('G',g).replace('T.','g_0153abc4_.'))
r,D=bat.score('00aa81d8',V,fl=['-O2']); print(r); k=r.index(min(r)); bat.show('00aa81d8',D[k],900); print(V[k][-500:])
