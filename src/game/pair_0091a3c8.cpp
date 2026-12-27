#include "wkc2.h"
struct S;
extern "C" { static void __attribute__((noinline)) stub_00919f30(S* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern char g_0135dbe0[]; extern const char g_01364250[]; typedef const void* __attribute__((may_alias)) vp; struct S { S() {} vp vt; char c[31]; char z; char d[104]; bool e, f; char y[2]; int g; }; struct S2 { vp vt; char c[31]; char z; };
static inline S2* tp(S* s) { return (S2*)s; }
struct B { B(S* a) { a->vt = g_0135dbe0; tp(a)->vt = g_01364250; __builtin_memcpy(tp(a)->c, "CMenu_GeoramaEdit_AnsDevelopment", 32); tp(a)->z = 0; } };
extern "C" void fn_0091a3c8(S* a) { B b(a); a->g = 180; a->f = 0; stub_00919f30(a); a->e = 0; }
