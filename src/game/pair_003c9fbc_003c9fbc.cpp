#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct X { char p[184]; u32 a : 17; bool b : 1; u32 c : 14; int B() const { return b; } bool C() const { return b; } };X* __attribute__((noinline)) stub_003c9d04(void* a, u16 i) { g_any++; return (X*)g_any; }
u32 __attribute__((noinline)) stub_003c9d40(void* a) { g_any++; return g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
extern "C" u16 fn_003c9fbc(void* a) { u16 n = 0; for (int i = 0; i < stub_003c9d40(a); i++) if (stub_003c9d04(a, i)->b) n++; return n; }
