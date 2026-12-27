exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h3='struct Tb { int a, b; }; struct Ts { int on; Tb* p; int n; }; extern "C" { extern const Tb g_013548dc_[]; extern Ts g_0153abc4_; int fn_00aa8158(const void*, const void*); Tb* fn_00aa6780(int, int); void fn_00bc9690(void*, u32, u32, int (*)(const void*, const void*)); void fn_00aa8188(); }\n'
for g in ('extern Tb',):
 H=h3 if g[0]=='e' else h3
 for cn in ('while (g_013548dc_[g_0153abc4_.n].a) g_0153abc4_.n++;','{ int i = 0; int n = 0; while (g_013548dc_[i].a) { i++; n++; } g_0153abc4_.n = n; }','for (int i = 0; g_013548dc_[i].a; i++) g_0153abc4_.n = i + 1;','for (int i = 0; g_013548dc_[i].a; i++) ++g_0153abc4_.n;'):
  for cp in ('for (int i = 0; g_013548dc_[i].a; i++) g_0153abc4_.p[i] = g_013548dc_[i];','for (int i = 0; g_013548dc_[i].a; i++) { g_0153abc4_.p[i].a = g_013548dc_[i].a; g_0153abc4_.p[i].b = g_013548dc_[i].b; }','for (int i = 0; g_013548dc_[i].a; i++) d[i] = g_013548dc_[i];'):
   O.append((H,'g_0153abc4_.on = 1; g_0153abc4_.p = 0; g_0153abc4_.n = 0; %s Tb* d = g_0153abc4_.p = fn_00aa6780(g_0153abc4_.n * 8, 1); if (!g_0153abc4_.p) { fn_00aa8188(); return 0; } %s fn_00bc9690(g_0153abc4_.p, g_0153abc4_.n, 8, fn_00aa8158); return 1;'%(cn,cp)))
A('00aa81d8','','v',O,'int',900)
