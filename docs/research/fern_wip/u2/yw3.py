import os
S_=os.environ['S']; z=open(S_+'/u2/yw1.py').read().split("O=[(h,b)]")[0]; exec(z)
e='if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxvo.c", 178, "invalid category range (%d,%d,%d,%d)\\n", k, x, a, b);'
O=[]
RG='struct Rg { int a, b, c, d; }; '
F=[('struct Gc { int z[3]; int m_12, m_16; int y[27]; struct { int h[3]; Rg r[32]; } m_128; };','g_01539b38_.m_128.r[k]'),
('struct Bk { int h[3]; Rg r[8]; }; struct Gc { Bk m_0; int m_140[1]; };',None),
('struct Pg { int w[4]; }; struct Gc { int z[3]; int m_12, m_16; int y[27]; Pg m_128[33]; };','(*(Rg*)&g_01539b38_.m_128[k].w[3])'),
('struct Gc { int z[3]; int m_12, m_16; int y[30]; Rg m_140[32]; };','g_01539b38_.m_140[k]')]
for g,a in F:
 if not a: continue
 h2=LG+RG+g+' extern "C" { extern Gc g_01539b38_; }\n'
 for ty in ('int',):
  for chk in ('int s = a + g_01539b38_.m_12; if (s < g_01539b38_.m_12 || g_01539b38_.m_16 < s) goto er; int t = b + g_01539b38_.m_12; if (t < g_01539b38_.m_12 || g_01539b38_.m_16 < t) goto er;','int lo = g_01539b38_.m_12; int s = a + lo; int hi = g_01539b38_.m_16; if (s < lo || hi < s) goto er; int t = b + lo; if (t < lo || hi < t) goto er;','int s = a + g_01539b38_.m_12; int t; if (!(g_01539b38_.m_12 <= s && g_01539b38_.m_16 >= s)) goto er; t = b + g_01539b38_.m_12; if (!(g_01539b38_.m_12 <= t && g_01539b38_.m_16 >= t)) goto er;'):
   for w in ('A.d = s; A.c = t - s + 1; A.a = s; A.b = t;','A.a = s; A.b = t; A.c = t - s + 1; A.d = s;'):
    O.append((h2,'if ((u32)k > 31 || x != 0 || a > b) { er: %s return; } { %s %s }'%(e,chk,w.replace('A',a))))
A('00aa7eac','int k, int x, int a, int b','iiii',O,'void',900)
O=[]
h3='struct Tb { int a, b; }; struct Ts { int on; Tb* p; int n; }; extern "C" { extern Tb g_013548dc_[]; extern Ts g_0153abc4_; int fn_00aa8158(const void*, const void*); Tb* fn_00aa6780(int, int); void fn_00bc9690(void*, u32, u32, int (*)(const void*, const void*)); void fn_00aa8188(); }\n'
for g in ('extern Tb g_013548dc_[]','Tb g_013548dc_[]'):
 H=h3 if g[0]=='e' else h3.replace('extern Tb g_013548dc_[]; ','').replace('extern "C" {','extern "C" { extern Tb g_013548dc_[4]; ')+'Tb g_013548dc_[4] = {{1, 1}};\n'
 for cn in ('while (g_013548dc_[g_0153abc4_.n].a) g_0153abc4_.n++;','{ int i = 0; int n = 0; while (g_013548dc_[i].a) { i++; n++; } g_0153abc4_.n = n; }','for (int i = 0; g_013548dc_[i].a; i++) g_0153abc4_.n = i + 1;','for (int i = 0; g_013548dc_[i].a; i++) ++g_0153abc4_.n;'):
  for cp in ('for (int i = 0; g_013548dc_[i].a; i++) g_0153abc4_.p[i] = g_013548dc_[i];','for (int i = 0; g_013548dc_[i].a; i++) { g_0153abc4_.p[i].a = g_013548dc_[i].a; g_0153abc4_.p[i].b = g_013548dc_[i].b; }','for (int i = 0; g_013548dc_[i].a; i++) d[i] = g_013548dc_[i];'):
   O.append((H,'g_0153abc4_.on = 1; g_0153abc4_.p = 0; g_0153abc4_.n = 0; %s Tb* d = g_0153abc4_.p = fn_00aa6780(g_0153abc4_.n * 8, 1); if (!g_0153abc4_.p) { fn_00aa8188(); return 0; } %s fn_00bc9690(g_0153abc4_.p, g_0153abc4_.n, 8, fn_00aa8158); return 1;'%(cn,cp)))
A('00aa81d8','','v',O,'int',900)
