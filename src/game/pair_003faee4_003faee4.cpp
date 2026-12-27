#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
char* __attribute__((noinline)) stub_003f9d44(void* a, int b) { g_any++; return (char*)g_any; }
bool __attribute__((noinline)) stub_003f9dc0(void* a, void* b) { g_any++; return g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { int id; s8 k; char p[3]; int a, b, c; void clr() {
id = 0;
*(int*)&k = 0;
a = 0;
b = 0;
c = 0;
 } }; struct L { char h[8]; E e[24]; };
extern "C" void fn_003faee4(void* a, int w, int id, s8 k) { L* l = (L*)stub_003f9d44(a, w); if (!l) return; E* e = l->e; for (int i = 0; i < 24; i++, e++) { if (stub_003f9dc0(a, e)) continue; if (e->id == id && (k == 0 || e->k == k)) { e->clr(); return; } } }
