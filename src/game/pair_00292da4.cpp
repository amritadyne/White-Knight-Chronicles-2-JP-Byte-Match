#include "wkc2.h"
#include "wkc2.h"
struct X { char p0[552]; u8 on; };
struct C { char z[100]; X* x; }; extern C* g_014fae3c;
extern "C" { void* fn_003103b8(X*, u32); void* fn_003105cc(X*, void*, u8, int); }
extern "C" { static void __attribute__((noinline)) stub_00292a04(void* p0, void* p1, void* p2, void* p3, u8 p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); } }
extern "C" void fn_00292da4(void* a, void* b, u32 k, u8 f, void* c, u8 g) { X* x = g_014fae3c->x; void* r = fn_003103b8(x, k); if (x->on) r = fn_003105cc(x, r, f, 0); stub_00292a04(a, b, r, c, g); }
