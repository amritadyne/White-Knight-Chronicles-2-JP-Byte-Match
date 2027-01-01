extern "C" void stub_any();
#include "wkc2.h"
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void fn_00c6b7a8(void*); }
extern int co __asm__("lbl_co");
extern "C" { void fn_00bcdf70(void*, u32, u32); void fn_00bce120(void*, u32, u32); void fn_00ae3450(void*, u32); }
extern void* g __asm__("lbl_G"); struct Mx_00b7b438 { int x[6]; inline void lk() { int r = fn_0105af08(this, 0); if (r) fn_00c6b7a8(fn_00c6d290(fn_00c61740(&co, "[mx] (error) sys_lwmutex_lock() failed in mxRenderEngine::WaitGpuIdle(), ret val = "), r)); } inline void ul() { if (fn_0105af28(this)) fn_00c6b7a8(fn_00c61740(&co, "[mx] (error) sys_lwmutex_unlock() failed in mxRenderEngine::WaitGpuIdle()")); } }; struct T_00b7b438 { int x[9]; u32 k; int y[194]; Mx_00b7b438 m; };
void f_00b7b438(T_00b7b438* t) { t->m.lk(); fn_00bcdf70(g, 64, t->k); fn_00bce120(g, 64, t->k); fn_00ae3450(g, t->k); t->k++; t->m.ul(); }
// as ._Z10f_00b7b438P10T_00b7b438 00b7b438
