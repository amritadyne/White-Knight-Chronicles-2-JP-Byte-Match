#include "wkc2.h"
struct Gp_00a2cec4 { char z[24]; int m_24; char m_28[4216]; }; extern "C" { extern u32 g_015305b8_[]; extern Gp_00a2cec4* g_014313c0_; }
extern "C" { void* memset(void*, int, unsigned int); void* memcpy(void*, const void*, unsigned int); }
extern "C" u32  fn_00a2e6f8(u32);
extern "C" u32  fn_00a32a04();
extern "C" u32  fn_00a329c8();
extern "C" int  fn_00a35344();
extern "C" int  fn_00a2dc64();
extern "C" u32 fn_00a40cb0(void*);
extern "C" u32  fn_00a40cb0(void*);
u32 f_00a2cec4() { u32 n = g_015305b8_[1]; if (n == 0) return 2; if (n > 1) { g_015305b8_[1] = n - 1; return 0; } u32 r = fn_00a2e6f8(fn_00a32a04()); if (r) return r; int k = fn_00a35344(); u32 e = fn_00a2e6f8(fn_00a329c8()); if (e) return e; if (k == 0) { e = fn_00a2e6f8(fn_00a40cb0(g_014313c0_->m_28)); if (e) return e; g_014313c0_->m_24 = 0; g_015305b8_[0] = 0; g_015305b8_[1] = 0; } fn_00a2dc64(); memset(g_014313c0_, 0, 4244); return k; }
// as ._Z10f_00a2cec4v 00a2cec4
