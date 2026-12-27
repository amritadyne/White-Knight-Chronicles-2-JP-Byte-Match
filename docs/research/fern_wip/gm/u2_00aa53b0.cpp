#include "wkc2.h"
struct Gd { char z[40]; u32 m_40; }; extern Gd g_01538dd0_; extern "C" { void fn_00a92494(u32); void fn_00aa0854(float); void fn_00a9baf0(float); void fn_00a870e8(float); void fn_00a803bc(float); void fn_00a89a68(float, int); void fn_00aa0630(float); void fn_00a915ac(u32); }
void f(float v, int t) { fn_00a92494(g_01538dd0_.m_40); if (!(v < 1.0f)) v = 1.0f; else if (v < 0.0f) v = 0.0f; fn_00aa0854(v); fn_00a9baf0(v); fn_00a870e8(v); fn_00a803bc(v); fn_00a89a68(v, t); fn_00aa0630(v); fn_00a915ac(g_01538dd0_.m_40); }
// as ._Z1ffi 00aa53b0
