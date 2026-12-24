extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }
extern char co[] __asm__("lbl_01552ac0");
struct Mx_00b7f018 { u32 x[6]; inline int lk() { int r = fn_0105af08(this, 0); if (r != 0) fn_00c6b7a8(fn_00c6d290(fn_00c61740(co, "[mx] (error) sys_lwmutex_lock() failed in mutex_lock(), ret val = "), r)); return r; } inline void ul() { if (fn_0105af28(this) != 0) fn_00c6b7a8(fn_00c61740(co, "[mx] (error) sys_lwmutex_unlock() failed in mutex_unlock()")); } };
struct Gs_00b7f018 { u32 z[4]; u64 n16; u64 m24; char z1[2208]; Mx_00b7f018 m; char z2[5]; bool b2269; char z3[14]; u32 n2284; }; Gs_00b7f018 g __asm__("lbl_01551208");
extern "C" u32* fn_0105ad88(u32);
void f_00b7f018() { if (!g.b2269) return; g.n16++; g.m.lk(); g.n2284++; if (g.n2284 >= g.m24) *fn_0105ad88(73) = 0; g.m.ul(); }
// as ._Z10f_00b7f018v 00b7f018
