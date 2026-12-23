extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" { void* fn_00bc47a0(int); void* fn_00bc47b0(void*, void*); }
extern "C" void __attribute__((noinline)) stub_002a9d28(void*, int, int) { stub_any();  }
extern "C" void __attribute__((noinline)) stub_002a9c60(void*, int, int, int) { stub_any();  }
struct Hv_002aac04 { void* p; Hv_002aac04(void* q) : p(q) { if (p) fn_00bc37a0(p); } ~Hv_002aac04() { rel(); } void rel() { if (p) { fn_00bc3740(p); p = 0; } } bool ok() const { return p != 0; } bool nil() const { return p == 0; } u32 id() const { return (u32)p; } int st() const { return p ? 1 : 0; } Hv_002aac04& operator=(const Hv_002aac04& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
extern "C" void fn_010566a4(void*, u32);
struct T_002aac04;
struct stub_W_002aac04 { int a, b; T_002aac04* t; void operator delete(void* p, __SIZE_TYPE__ n) { fn_010566a4(p, n); } stub_W_002aac04() __asm__("stub_002aaba4"); stub_W_002aac04(T_002aac04* q) { ini(); t = q; } void ini() __asm__("stub_002aaba4"); void* operator new(__SIZE_TYPE__ n)  { return fn_00bc47a0(n); } };
__attribute__((noinline)) stub_W_002aac04::stub_W_002aac04() { stub_any(); }
extern void* g_p;
struct T_002aac04 { char p[1024]; bool b; int c; char q[824]; Hv_002aac04 r; };
extern "C" int fn_002aac04(T_002aac04* t) { if (!t->r.ok()) { stub_W_002aac04* w = new stub_W_002aac04; w->t = t; t->r = Hv_002aac04(fn_00bc47b0(g_p, w)); } stub_002a9d28(t, 2, 0); stub_002a9c60(t, 2, 0, 0); t->b = 0; t->c = 0; return 0; }
// as .fn_002aac04 002aac04
