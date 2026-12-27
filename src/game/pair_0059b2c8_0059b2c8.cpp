#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void fn_0059ecb8();void __attribute__((noinline)) stub_0059b180(void* a, void** b, int c, void (*d)()) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct T { int k[100]; };
extern "C" void fn_0059b2c8(void* a, T* b, T* c, s16 d) { *c = *b; void* v[3] = {b, c, &d}; stub_0059b180(a, v, 3, fn_0059ecb8); }
