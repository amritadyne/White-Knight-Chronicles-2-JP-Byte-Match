#include "wkc2.h"
struct Os { char z[64]; }; extern "C" { extern Os g_01552ac0_; extern const char g_0120a958_[]; Os* fn_00c61740(void*, const char*); void fn_00c6b7a8(Os*); }
struct Tt { char z[12]; const char* m_12; };
void f(Tt* t, int n) { if (n <= 64) { for (int i = 0; i < n; i++) fn_00c61740(&g_01552ac0_, g_0120a958_); } fn_00c6b7a8(fn_00c61740(fn_00c61740(&g_01552ac0_, "texProj "), t->m_12)); }
// as ._Z1fP2Tti 00b0dfb4
