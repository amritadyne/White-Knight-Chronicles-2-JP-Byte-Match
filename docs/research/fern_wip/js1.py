from hv1 import *; from hpre import H
A=H()
B='static inline int bi(float f) { union { float f; int i; } u; u.f = f; return u.i; } static inline float fb(int i) { union { float f; int i; } u; u.i = i; return u.f; }\nstatic inline int sh(int e) { const int k = 23 - e; const int big = k >> 31; return (23 & ~big) - (k & ~big); }\n'
go('00c8be54',A+B+'''float f_(float f) { int i = bi(f); const int e = (((u32)i >> 23) & 255) - 127; i &= ~(((i & 0x7fffffff) - 1) >> 31); const int k = 23 - e; const int big = k >> 31; const int s = (23 & ~big) - (k & ~big); const int m = big | ((int)0xff800000 >> s); const int neg = e >> 31; const int sg = i >> 31;
 const int fr = i & ~m; const int up = sg & (0x800000 >> e) & -fr; return fb(((i + up) & (m & ~neg)) | (neg & (sg & 0xbf800000))); }
// as ._Z2f_f 00c8be54
''',[],sh=0)
go('00c8bfa4',A+B+'''int f_(float f) { int i = bi(f); const int ex = ((u32)i >> 23) & 255; const int e = ex - 127; const int sm = (ex - 151) >> 31; const int rs = (23 - e) & sm; const int s = (23 & sm) - rs; i &= ~(((i & 0x7fffffff) - 1) >> 31); const int m = ~sm | ((int)0xff800000 >> s); const int v = ((i & 0x7fffff) | 0x800000) & m; const int sg = i >> 31;
 int r = ((v * 2 - 1) | sg) - v + 1; r &= ~(e >> 31); r >>= rs; return r << ((ex - 150) & ~sm); }
// as ._Z2f_f 00c8bfa4
''',[],sh=0)
go('00c8bee4',A+B+'''int f_(float f) { int i = bi(f); const int ex = ((u32)i >> 23) & 255; const int e = ex - 127; const int sm = (ex - 151) >> 31; const int rs = (23 - e) & sm; const int s = (23 & sm) - rs; i &= ~(((i & 0x7fffffff) - 1) >> 31); const int m = ~sm | ((int)0xff800000 >> s); const int sg = i >> 31; const int neg = e >> 31; const int fr = i & ~m;
 const int up = sg & (0x800000 >> e) & -fr; int v = up + (i & ~neg); v = (v & 0x7fffff) | (~neg & 0x800000) | (sg & neg & 0x800000); v &= m;
 int r = ((v * 2 - 1) | sg) - v + 1; r >>= rs; return r << ((ex - 150) & ~sm); }
// as ._Z2f_f 00c8bee4
''',[],sh=0)
