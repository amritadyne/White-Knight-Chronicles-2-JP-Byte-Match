#include "wkc2.h"
struct T;
extern "C" void fn_00adfefc(void*);
extern "C" void fn_00ab6d6c(void*);
extern "C" void fn_00ab6ca0(void*, u32, int);
struct Mx { u64 z[5]; };
struct Bx { u32 b[3]; };
struct Al { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct SG { u32 z[2]; Al* al; };
extern SG sg __asm__("lbl_0141c5d8");
extern "C" bool fn_00c5eb48(T*);
extern "C" void stub_any();
extern "C" { static __attribute__((noinline)) void fn_00ac8dd8(T*) { stub_any(); __asm__ volatile(""); } }
struct T { virtual ~T(); static void operator delete(void* p) { fn_00ab6ca0(p, 0x10000100, 2); } Bx b4; Mx m; T* nx; u32 z2[5]; u32 n; u32 z3; void** a; };
T::~T() { fn_00c5eb48(this); fn_00ac8dd8(this); if (a) { for (u32 i = 0; i < n; i++) { if (a[i]) sg.al->v1(a[i], 0x10020100, 0, 0); a[i] = 0; } sg.al->v1(a, 0x10010102, 0, 0); a = 0; } fn_00adfefc(&m); fn_00ab6d6c(&b4); }
// as ._ZN1TD0Ev 00ac8edc
// as ._ZN1TD1Ev 00ac9074
// as ._ZN1TD2Ev 00ac91ec
