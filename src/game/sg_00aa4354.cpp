#include "wkc2.h"
struct Nt_00aa4354 { char z[34]; s16 m_34; char z2[272]; int m_308, m_312; }; extern "C" { int fn_00a79a6c(int); int fn_00a7a020(int); void fn_00a813d0(int, int); int fn_00a81078(int); int fn_00a79d60(int); void* fn_00a80fa4(int); void fn_00a7a824(int, void*, int); void fn_00a80ec0(int, int); int fn_00a81310(int); void fn_00a79b20(int); }
static inline int mn(int a, int b) { return a < b ? a : b; }
void f_00aa4354(int z0, int n_) { int h = ((Nt_00aa4354*)n_)->m_308, g = ((Nt_00aa4354*)n_)->m_312; if (fn_00a79a6c(((Nt_00aa4354*)n_)->m_34) == 0 && fn_00a7a020(((Nt_00aa4354*)n_)->m_34)) fn_00a813d0(((Nt_00aa4354*)n_)->m_308, 0); for (;;) { int a = fn_00a81078(h); if (a >= fn_00a79d60(g)) a = fn_00a79d60(g); if (a <= 0) break; fn_00a7a824(g, fn_00a80fa4(h), a); fn_00a80ec0(h, a); if (fn_00a81310(h)) break; } if (fn_00a81310(h)) fn_00a79b20(g); }
// as ._Z10f_00aa4354ii 00aa4354
