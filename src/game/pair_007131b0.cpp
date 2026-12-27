#include "wkc2.h"
extern const char g_0135dbe0[]; extern const char g_01360018[]; typedef const void* __attribute__((may_alias)) vp; struct S { vp vt; char c[31]; char z; char d[96]; u8 e; char f[791]; u8 g; }; struct S2 { vp vt; char c[31]; char z; char d[96]; u8 e; char f[791]; u8 g; };
static inline S2* tp(S* s) { return (S2*)s; }
struct B { B(S* a) { a->vt = g_0135dbe0; tp(a)->vt = g_01360018; __builtin_memcpy(tp(a)->c, "CMenu_GeoNet_Mail_DeleteConfirm", 32); tp(a)->z = 0; } };
extern "C" void fn_007131b0(S* a) { B b(a); a->e = 0; a->g = 0; }
