#include "wkc2.h"
struct Os_00b0dfb4 { char z[64]; }; extern "C" { extern Os_00b0dfb4 g_01552ac0_; extern const char g_0120a958_[]; Os_00b0dfb4* fn_00c61740(void*, const char*); void fn_00c6b7a8(Os_00b0dfb4*); }
struct Tt_00b0dfb4 { char z[12]; const char* m_12; };
void f_00b0dfb4(Tt_00b0dfb4* t, int n) { if (n <= 64) { for (int i = 0; i < n; i++) fn_00c61740(&g_01552ac0_, g_0120a958_); } fn_00c6b7a8(fn_00c61740(fn_00c61740(&g_01552ac0_, "texProj "), t->m_12)); }
// as ._Z10f_00b0dfb4P11Tt_00b0dfb4i 00b0dfb4
