#include "wkc2.h"
struct T_00ac8edc;
extern "C" void fn_00adfefc(void*);
extern "C" void fn_00ab6d6c(void*);
extern "C" void fn_00ab6ca0(void*, u32, int);
struct Mx_00ac8edc { u64 z[5]; };
struct Bx_00ac8edc { u32 b[3]; };
struct Al_00ac8edc { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct SG_00ac8edc { u32 z[2]; Al_00ac8edc* al; };
extern SG_00ac8edc sg __asm__("lbl_0141c5d8");
extern "C" bool fn_00c5eb48(T_00ac8edc*);
extern "C" void stub_any();
extern "C" { static __attribute__((noinline)) void stub_fn_00ac8dd8(T_00ac8edc*) { stub_any(); __asm__ volatile(""); } }
struct T_00ac8edc { virtual ~T_00ac8edc(); static void operator delete(void* p) { fn_00ab6ca0(p, 0x10000100, 2); } Bx_00ac8edc b4; Mx_00ac8edc m; T_00ac8edc* nx; u32 z2[5]; u32 n; u32 z3; void** a; };
T_00ac8edc::~T_00ac8edc() { fn_00c5eb48(this); stub_fn_00ac8dd8(this); if (a) { for (u32 i = 0; i < n; i++) { if (a[i]) sg.al->v1(a[i], 0x10020100, 0, 0); a[i] = 0; } sg.al->v1(a, 0x10010102, 0, 0); a = 0; } fn_00adfefc(&m); fn_00ab6d6c(&b4); }
// as ._ZN10T_00ac8edcD0Ev 00ac8edc
// as ._ZN10T_00ac8edcD1Ev 00ac9074
// as ._ZN10T_00ac8edcD2Ev 00ac91ec
